# Import dependencies
import time

def make_request_with_backoff(client, model="gpt-4.1-nano", messages=[], tools=None, tool_choice=None, max_retries=3, initial_delay=1, backoff_factor=2):
    """
    Make a request with backoff
    
    Args:
        client: The client to make the request with
        model: The model to use
        messages: The messages to send
        tools: The tools to use
        tool_choice: The tool choice to use
    """

    # Initialize variables
    retries = 0
    delay = initial_delay

    # While still retries left
    while retries < max_retries:
        try:
            response = client.chat.completions.create(
                model=model,
                messages=messages,
                tools=tools, # Will default to None if not provided
                tool_choice=tool_choice # Will default to None if not provided
            )
            return response
        except Exception as e:
            print(f"Error: {e}")
            retries += 1
            delay *= backoff_factor
            print(f"Retrying in {delay} seconds...\n")
            time.sleep(delay)
    return None


class CostTracker: 
    """
    TODO Documentation
    """
    def __init__(self, model="gpt-4.1-nano", section_cost=0, total_cost=0):
        self.__model = model
        self.__section_cost = section_cost
        self.__total_cost = total_cost

        if model == "gpt-4o":
            self.__input_rate = 0.0000025   # $2.50 per 1M input tokens
            self.__output_rate = 0.000010   # $10.00 per 1M output tokens
        elif model == "gpt-4o-mini":
            self.__input_rate = 0.00000015  # $0.15 per 1M input tokens
            self.__output_rate = 0.00000060 # $0.60 per 1M output tokens
        elif model == "gpt-4.1-nano":
            self.__input_rate = 0.00000010  # $0.10 per 1M input tokens
            self.__output_rate = 0.00000040 # $0.40 per 1M output tokens
        else:
            raise ValueError(f"Model {model} not supported")
    
    # Properties make the variables "private ish", but still accessible through name mangling
    @property 
    def model(self): # Getter, returns the model but discourages direct access to change values
        return self.__model
    
    @property
    def total_cost(self): # Getter, returns the total cost but discourages direct access to change values
        return self.__total_cost

    @property
    def input_rate(self): # Getter, returns the input rate but discourages direct access to change values
        return self.__input_rate
    
    @property
    def output_rate(self): # Getter, returns the output rate but discourages direct access to change values
        return self.__output_rate
        

    def track_cost(self, input_tokens, output_tokens=0):
        """
        TODO Documentation
        """

        total_tokens = input_tokens + output_tokens
        query_cost = (input_tokens * self.__input_rate) + (output_tokens * self.__output_rate)
        self.__total_cost += query_cost

        # Output
        print(f"Query cost: ${query_cost:.6f} = ({total_tokens} tokens)")
        print(f"Total running cost: {self.__total_cost:.6f}")
