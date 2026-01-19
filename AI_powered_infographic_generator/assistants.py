#!/usr/bin/env python

# Import essential libraries for environment handling, file operations, and API access
import os  # Operating system interaction
import re  # Regular expressions for pattern matching and substitution
from pathlib import Path  # Cross-platform file path management
from openai import OpenAI  # OpenAI API SDK
from dotenv import load_dotenv  # Load .env environment variables

# Load environment variables from the .env file
load_dotenv()
load_dotenv(override=True)

# Retrieve the OpenAI API key from environment variables
api_key = os.getenv("OPENAI_API_KEY")
print("Using API key:", api_key)  # Debug output to confirm API key is loaded

class ManageAssistants:
    def __init__(self):
        """
        Initialize OpenAI client with the loaded API key and start the CLI menu.
        """
        self.client = OpenAI(api_key=api_key)
        self.main_menu()

    def main_menu(self):
        """
        Display menu options for managing assistants and vector stores.
        Loop continuously until user chooses to exit.
        """
        while True:
            print("\n===== Assistants & Vector Stores Manager =====")
            print("[1] List all assistants")
            print("[2] List all vector stores")
            print("[3] List files (purpose=assistants)")
            print("[4] Create new assistant")
            print("[5] Create new vector store")
            print("[6] Attach vector store to assistant")
            print("[7] Delete vector store")
            print("[8] Upload file")
            print("[9] Delete file")
            print("[10] Add files to vector store")
            print("[11] Edit system prompt")
            print("[99] Set .env Assistant ID")
            print("[0] Exit")

            # Get the user's menu choice
            choice = input("\nEnter your choice: ").strip()

            # Route the choice to the corresponding function
            if choice == "1":
                self.list_assistants()
            elif choice == "2":
                self.list_vector_stores()
            elif choice == "3":
                self.list_files()
            elif choice == "4":
                self.create_assistant()
            elif choice == "5":
                self.create_vector_store()
            elif choice == "6":
                self.attach_vector_store_to_assistant()
            elif choice == "7":
                self.delete_vector_store()
            elif choice == "8":
                self.upload_file()
            elif choice == "9":
                self.delete_file()
            elif choice == "10":
                self.add_files_to_vector_store()
            elif choice == "11":
                self.edit_system_prompt()
            elif choice == "99":
                self.set_env_assistant_id()
            elif choice == "0":
                print("Exiting...")
                break
            else:
                print("Invalid choice, please try again.")

    def list_assistants(self):
        """
        List all assistants, their vector stores, and the files attached to each store.
        """
        print("Using API key:", api_key)
        try:
            response = self.client.beta.assistants.list()
            assistants_list = response.data  # Fetch assistant objects
            if not assistants_list:
                print("No assistants found.\n")
                return

            print("\n=== Assistants ===")
            for asst in assistants_list:
                asst_id = asst.id
                asst_name = asst.name or "(unnamed)"
                asst_model = asst.model

                # Extract vector store IDs attached to the assistant
                tool_resources_obj = asst.tool_resources
                if tool_resources_obj and tool_resources_obj.file_search:
                    vs_ids = tool_resources_obj.file_search.vector_store_ids or []
                else:
                    vs_ids = []

                print(f"\nAssistant: {asst_name} [ID={asst_id}, model={asst_model}]")

                if not vs_ids:
                    print("  No vector store attached.")
                else:
                    print(f"  Vector store(s): {vs_ids}")

                    # For each attached vector store, list its files
                    for vs_id in vs_ids:
                        try:
                            vs_obj = self.client.beta.vector_stores.retrieve(vector_store_id=vs_id)
                            vs_name = vs_obj.name or "(unnamed)"
                            print(f"    Vector Store: {vs_name} (ID={vs_id})")

                            vs_files_response = self.client.beta.vector_stores.files.list(vs_id)
                            vs_file_list = vs_files_response.data
                            if not vs_file_list:
                                print("      (No files in this vector store.)")
                            else:
                                print("      Files in vector store:")
                                for vs_file in vs_file_list:
                                    file_id = vs_file.id
                                    f_obj = self.client.files.retrieve(file_id)
                                    file_name = f_obj.filename
                                    print(f"        - {file_name} [ID={file_id}]")
                        except Exception as e:
                            print(f"    Error retrieving vector store or files: {e}")
            print("")
        except Exception as e:
            print(f"Error listing assistants: {e}")

    def list_vector_stores(self):
        """
        List all vector stores, show file counts, list files, and note assistant attachments.
        """
        try:
            vs_response = self.client.beta.vector_stores.list()
            vector_stores = vs_response.data

            asst_response = self.client.beta.assistants.list()
            assistants = asst_response.data

            if not vector_stores:
                print("No vector stores found.\n")
                return

            print("\n=== Vector Stores ===")
            for vs in vector_stores:
                vs_id = vs.id
                vs_name = vs.name or "(unnamed)"
                fc = vs.file_counts
                if fc:
                    in_progress = fc.in_progress
                    completed = fc.completed
                    total_files = fc.total
                else:
                    in_progress = 0
                    completed = 0
                    total_files = 0

                print(f"\nVector Store: {vs_name} [ID={vs_id}]")
                print(f"  File counts: {completed} completed, {in_progress} in progress, total={total_files}")

                try:
                    vs_files_response = self.client.beta.vector_stores.files.list(vs_id)
                    vs_file_list = vs_files_response.data
                    if not vs_file_list:
                        print("  No files currently in this vector store.")
                    else:
                        print("  Files in this vector store:")
                        for vs_file in vs_file_list:
                            file_id = vs_file.id
                            f_obj = self.client.files.retrieve(file_id)
                            file_name = f_obj.filename
                            print(f"    - {file_name} [ID={file_id}]")
                except Exception as e:
                    print(f"  Error retrieving store files: {e}")

                # Determine which assistants (if any) are using this vector store
                attached_to = []
                for asst in assistants:
                    if not asst.tool_resources:
                        continue
                    fs_obj = asst.tool_resources.file_search
                    if fs_obj and fs_obj.vector_store_ids:
                        if vs_id in fs_obj.vector_store_ids:
                            attached_to.append(asst.name or asst.id)

                if attached_to:
                    print(f"  Attached to: {', '.join(attached_to)}")
                else:
                    print("  Not attached to any assistant.")

            print("")
        except Exception as e:
            print(f"Error listing vector stores: {e}")

    def list_files(self):
        """
        List all uploaded files with purpose 'assistants' and their metadata.
        """
        try:
            file_resp = self.client.files.list(purpose="assistants")
            files_data = file_resp.data

            if not files_data:
                print("No files found for purpose='assistants'.\n")
                return

            print("\n=== Files (purpose=assistants) ===")
            for f in files_data:
                f_id = f.id
                f_name = f.filename
                f_created = f.created_at
                print(f"- File: {f_name} [ID={f_id}, created_at={f_created}]")
            print("")
        except Exception as e:
            print(f"Error listing files: {e}")

    def create_assistant(self):
        """
        Prompt the user to enter details and create a new assistant with optional instructions.
        """
        name = input("Enter a name for the new assistant: ")
        model = input("Enter a model (e.g. gpt-4o, gpt-3.5-turbo, etc.): ")
        instructions = input("Enter system instructions (optional): ").strip()
        try:
            created_asst = self.client.beta.assistants.create(
                name=name,
                model=model,
                instructions=instructions or None,
                tools=[{"type": "file_search"}],
            )
            print(f"Created assistant: {created_asst.name} [ID={created_asst.id}]\n")
        except Exception as e:
            print(f"Error creating assistant: {e}")

    def create_vector_store(self):
        """
        Prompt the user for a name and create a new vector store using OpenAI API.
        """
        name = input("Enter a name for the new vector store: ")  # Prompt user input
        try:
            new_vs = self.client.beta.vector_stores.create(name=name)  # API call to create vector store
            print(f"Created vector store: {new_vs.name} [ID={new_vs.id}]\n")  # Confirm success
        except Exception as e:
            print(f"Error creating vector store: {e}")  # Handle and report errors

    def attach_vector_store_to_assistant(self):
        """
        Let the user pick an assistant, pick a vector store, and attach them by updating
        tool_resources.file_search.vector_store_ids.
        """
        try:
            # Retrieve a list of existing assistants
            asst_list = self.client.beta.assistants.list().data
        except Exception as e:
            print(f"Error listing assistants: {e}")
            return

        if not asst_list:
            print("No assistants exist. Please create one first.\n")
            return

        # Display list of assistants for selection
        print("\nChoose an assistant to attach a vector store to:")
        for idx, a in enumerate(asst_list, start=1):
            print(f"[{idx}] {a.name or '(unnamed)'} (ID={a.id})")

        # Get user's assistant choice
        choice = input("\nEnter number: ")
        try:
            choice_num = int(choice)
            if choice_num < 1 or choice_num > len(asst_list):
                print("Invalid choice.\n")
                return
        except ValueError:
            print("Invalid choice.\n")
            return
        selected_asst = asst_list[choice_num - 1]

        try:
            # Retrieve all vector stores
            vs_list = self.client.beta.vector_stores.list().data
        except Exception as e:
            print(f"Error listing vector stores: {e}")
            return

        if not vs_list:
            print("No vector stores exist. Please create one first.\n")
            return

        # Display vector stores for selection
        print("\nChoose a vector store to attach:")
        for idx, vs in enumerate(vs_list, start=1):
            print(f"[{idx}] {vs.name or '(unnamed)'} (ID={vs.id})")

        vs_choice = input("\nEnter number: ")
        try:
            vs_num = int(vs_choice)
            if vs_num < 1 or vs_num > len(vs_list):
                print("Invalid choice.\n")
                return
        except ValueError:
            print("Invalid choice.\n")
            return
        selected_vs = vs_list[vs_num - 1]

        # Get current vector store IDs (if any) for the selected assistant
        tool_res_obj = selected_asst.tool_resources  # May be None
        file_search_obj = tool_res_obj.file_search if (tool_res_obj and tool_res_obj.file_search) else None
        current_vs_ids = file_search_obj.vector_store_ids if (file_search_obj and file_search_obj.vector_store_ids) else []

        # Avoid duplicate attachments
        if selected_vs.id in current_vs_ids:
            print("That vector store is already attached.\n")
            return

        # Add the new vector store ID to the list
        updated_vs_ids = list(current_vs_ids) + [selected_vs.id]

        try:
            # Update assistant with the new list of vector stores
            updated_asst = self.client.beta.assistants.update(
                assistant_id=selected_asst.id,
                tool_resources={
                    "file_search": {
                        "vector_store_ids": updated_vs_ids
                    }
                }
            )
            print(f"Vector store {selected_vs.id} is now attached to assistant {updated_asst.id}.\n")
        except Exception as e:
            print(f"Error attaching vector store: {e}")


    def delete_vector_store(self):
        """
        Let user pick a vector store to delete it.
        """
        try:
            # Get a list of all vector stores
            vs_list = self.client.beta.vector_stores.list().data
        except Exception as e:
            print(f"Error listing vector stores: {e}")
            return

        if not vs_list:
            print("No vector stores to delete.\n")
            return

        # Display all vector stores to choose from
        print("\nPick a vector store to delete:")
        for i, vs in enumerate(vs_list, start=1):
            print(f"[{i}] {vs.name or '(unnamed)'} (ID={vs.id})")

        choice = input("\nEnter number: ")
        try:
            choice_num = int(choice)
            if choice_num < 1 or choice_num > len(vs_list):
                print("Invalid choice.\n")
                return
        except ValueError:
            print("Invalid choice.\n")
            return

        # Confirm deletion with the user
        target_vs = vs_list[choice_num - 1]
        confirm = input(f"Type 'YES' to confirm deleting vector store [{target_vs.id}]: ")
        if confirm == "YES":
            try:
                # Delete the selected vector store
                self.client.beta.vector_stores.delete(vector_store_id=target_vs.id)
                print(f"Deleted vector store: {target_vs.id}\n")
            except Exception as e:
                print(f"Error deleting vector store: {e}")
        else:
            print("Operation canceled.\n")


    def upload_file(self):
        """
        Upload a local file (with purpose='assistants') to OpenAI so it can be used with vector stores.
        """
        # Prompt the user for the path to the local file
        path = input("Enter local path to the file: ")
        try:
            # Attempt to open the file in binary mode
            with open(path, "rb") as f:
                # Upload the file to OpenAI's API with the intended purpose
                resp = self.client.files.create(file=f, purpose="assistants")
            # Inform the user of success
            print(f"Uploaded file: {resp.filename} [ID={resp.id}]\n")
        except FileNotFoundError:
            # Handle the case where the file path is invalid
            print("File not found. Check your path.\n")
        except Exception as e:
            # Handle and report any other error
            print(f"Error uploading file: {e}")


    def delete_file(self):
        """
        Let the user pick a file (purpose='assistants') and delete it from OpenAI's file list.
        """
        try:
            # Retrieve list of files uploaded for assistants
            file_list = self.client.files.list(purpose="assistants").data
        except Exception as e:
            print(f"Error listing files: {e}")
            return

        if not file_list:
            print("No files found to delete.\n")
            return

        # Display a list of files to the user
        print("\nPick a file to delete:")
        for i, f in enumerate(file_list, start=1):
            print(f"[{i}] {f.filename} (ID={f.id})")

        # Ask for user input to select which file to delete
        choice = input("\nEnter number: ")
        try:
            choice_num = int(choice)
            if choice_num < 1 or choice_num > len(file_list):
                print("Invalid choice.\n")
                return
        except ValueError:
            print("Invalid choice.\n")
            return

        # Fetch the selected file object
        target_file = file_list[choice_num - 1]

        # Ask the user to confirm deletion
        confirm = input(f"Type 'YES' to confirm deleting file [{target_file.filename}]: ")
        if confirm == "YES":
            try:
                # Call the API to delete the file
                self.client.files.delete(target_file.id)
                print(f"Deleted file: {target_file.filename} [{target_file.id}]\n")
            except Exception as e:
                print(f"Error deleting file: {e}")
        else:
            print("Operation canceled.\n")


    def add_files_to_vector_store(self):
        """
        Attach one or more uploaded assistant files to a vector store using OpenAI’s file_batches API.
        """
        try:
            # Get a list of all available vector stores
            vs_list = self.client.beta.vector_stores.list().data
        except Exception as e:
            print(f"Error listing vector stores: {e}")
            return

        if not vs_list:
            print("No vector stores exist. Please create one first.\n")
            return

        # Display vector stores for user selection
        print("\nChoose a vector store to attach files to:")
        for idx, vs in enumerate(vs_list, start=1):
            vs_name = vs.name or "(unnamed)"
            vs_id = vs.id
            print(f"[{idx}] {vs_name} (ID={vs_id})")

        # Ask the user to select a vector store by number
        choice = input("\nEnter number: ")
        try:
            choice_num = int(choice)
            if choice_num < 1 or choice_num > len(vs_list):
                print("Invalid choice.\n")
                return
        except ValueError:
            print("Invalid choice.\n")
            return
        selected_vs = vs_list[choice_num - 1]
        vs_id = selected_vs.id

        try:
            # List all files uploaded for assistant use
            files_response = self.client.files.list(purpose="assistants")
            all_files = files_response.data
        except Exception as e:
            print(f"Error listing files: {e}")
            return

        if not all_files:
            print("No uploaded files found. Try [8] Upload file first.\n")
            return

        # Show all files to user and ask them which ones to attach
        print("\nChoose which files to attach to this vector store.")
        print("Enter multiple numbers separated by commas, or a single number.")
        for i, f in enumerate(all_files, start=1):
            print(f"[{i}] {f.filename} (ID={f.id})")

        # Capture user's file selections
        choice_files = input("\nEnter number(s), e.g. '1,2': ").strip()
        if not choice_files:
            print("No choice entered. Cancelling.\n")
            return

        try:
            # Parse user input into a list of indices
            chosen_indexes = [int(x.strip()) for x in choice_files.split(",")]
        except ValueError:
            print("Invalid choice.\n")
            return

        # Validate all indices
        valid_indexes = []
        for idx_val in chosen_indexes:
            if 1 <= idx_val <= len(all_files):
                valid_indexes.append(idx_val)
            else:
                print(f"Skipping invalid index {idx_val}.")

        if not valid_indexes:
            print("No valid file choices. Cancelling.\n")
            return

        # Get file IDs corresponding to user selections
        chosen_file_ids = [all_files[i - 1].id for i in valid_indexes]

        print(f"\nAttaching files to vector store {vs_id}: {chosen_file_ids}")

        try:
            # Use batch API to attach files to the selected vector store
            batch = self.client.beta.vector_stores.file_batches.create_and_poll(
                vector_store_id=vs_id,
                file_ids=chosen_file_ids
            )
            print(f"File batch status: {batch.status}")

            # Report how many files succeeded, failed, or are in progress
            fc = batch.file_counts
            if fc:
                print(f"In progress: {fc.in_progress}, completed: {fc.completed}, total: {fc.total}")
            else:
                print("No file counts returned.")
        except Exception as e:
            print(f"Error attaching files to vector store: {e}")

        print("\nDone adding files to vector store.\n")


    def set_env_assistant_id(self):
        """
        List all assistants, let the user pick one, and write that assistant's ID to the .env file.
        This allows other parts of the application to know which assistant ID to use by default.
        """
        try:
            # Retrieve a list of all assistants from the OpenAI API
            asst_list = self.client.beta.assistants.list().data
        except Exception as e:
            print(f"Error listing assistants: {e}")
            return

        if not asst_list:
            print("No assistants exist. Please create one first.\n")
            return

        # Display all available assistants for selection
        print("\nChoose an assistant to set as the .env ASSISTANT_ID:")
        for idx, a in enumerate(asst_list, start=1):
            a_name = a.name or "(unnamed)"
            a_id = a.id
            print(f"[{idx}] {a_name} (ID={a_id})")

        # Prompt user to choose one by number
        choice = input("\nEnter number: ")
        try:
            choice_num = int(choice)
            if choice_num < 1 or choice_num > len(asst_list):
                print("Invalid choice.\n")
                return
        except ValueError:
            print("Invalid choice.\n")
            return

        # Identify the chosen assistant
        chosen_asst = asst_list[choice_num - 1]
        chosen_id = chosen_asst.id

        # Determine the path to the .env file (4 directories up from this script's location)
        env_file_path = Path(__file__).resolve().parents[4] / ".env"

        # Create the .env file if it doesn't exist
        if not env_file_path.exists():
            print(f"No .env file found at {env_file_path}; creating it.")
            env_file_path.touch()

        # Read the current contents of the .env file
        content = env_file_path.read_text(encoding="utf-8")

        # Define regex to look for an existing ASSISTANT_ID line
        pattern = re.compile(r'^ASSISTANT_ID=.*$', re.MULTILINE)
        new_line = f"ASSISTANT_ID={chosen_id}"

        # If ASSISTANT_ID already exists, replace it; otherwise, append it
        if pattern.search(content):
            content = pattern.sub(new_line, content)
        else:
            if not content.endswith("\n"):
                content += "\n"
            content += new_line + "\n"

        # Save the updated content back to the .env file
        env_file_path.write_text(content, encoding="utf-8")

        # Notify user of success
        print(f"\nUpdated .env at {env_file_path} with ASSISTANT_ID={chosen_id}")
        print("Done! Remember to reload your environment or restart the server if needed.\n")


    def edit_system_prompt(self):
        """
        Allow the user to select an assistant and modify its system prompt (instructions).
        The system prompt guides how the assistant behaves in conversations.
        """
        try:
            # Fetch all available assistants
            asst_list = self.client.beta.assistants.list().data
        except Exception as e:
            print(f"Error listing assistants: {e}")
            return

        if not asst_list:
            print("No assistants found. Please create one first.\n")
            return

        # Display all assistants for user to choose from
        print("\nChoose an assistant to edit its system prompt:")
        for idx, asst in enumerate(asst_list, start=1):
            print(f"[{idx}] {asst.name or '(unnamed)'} (ID={asst.id})")

        # User selects assistant by number
        choice = input("\nEnter number: ").strip()
        try:
            choice_num = int(choice)
            if choice_num < 1 or choice_num > len(asst_list):
                print("Invalid choice.\n")
                return
        except ValueError:
            print("Invalid choice.\n")
            return

        # Get the selected assistant object
        selected_asst = asst_list[choice_num - 1]

        # Display the current system prompt if available
        current_prompt = selected_asst.instructions or "None"
        print(f"\nCurrent system prompt: {current_prompt}")

        # Ask the user for a new system prompt
        new_prompt = input("Enter new system prompt (instructions): ").strip()

        try:
            # Update the assistant with the new instructions
            updated_asst = self.client.beta.assistants.update(
                assistant_id=selected_asst.id,
                instructions=new_prompt or None  # Clear prompt if input was blank
            )
            print(f"\nAssistant {updated_asst.id} updated with new instructions.\n")
        except Exception as e:
            print(f"Error updating assistant: {e}")


if __name__ == "__main__":
    ManageAssistants()
