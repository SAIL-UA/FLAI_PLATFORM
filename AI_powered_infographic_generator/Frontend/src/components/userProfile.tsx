import React, { useEffect, useState } from "react";
import { api } from "../utils/api";
import { assetUrl } from "../utils/assets";

const UserProfile = () => {
  const [userProfile, setUserProfile] = useState<any>(null);
  const [formData, setFormData] = useState({
    first_name: "",
    last_name: "",
    phone_number: "",
    address: "",
    age: "",
    gender: "",
    education_level: "",
    employment_status: "",
    household_composition: "",
    income: "",
  });

  useEffect(() => {
    const storedUser = localStorage.getItem("userProfile");

    if (storedUser) {
      try {
        const parsedUser = JSON.parse(storedUser);
        console.log("Loaded profile from localStorage:", parsedUser);

        if (parsedUser && parsedUser.profile) {
          setUserProfile(parsedUser);
          setFormData({
            first_name: parsedUser.profile.first_name || "",
            last_name: parsedUser.profile.last_name || "",
            phone_number: parsedUser.profile.phone_number || "",
            address: parsedUser.profile.address || "",
            age: parsedUser.profile.age ? String(parsedUser.profile.age) : "",
            gender: parsedUser.profile.gender || "",
            education_level: parsedUser.profile.education_level || "",
            employment_status: parsedUser.profile.employment_status || "",
            household_composition:
              parsedUser.profile.household_composition || "",
            income: parsedUser.profile.income
              ? String(parsedUser.profile.income)
              : "",
          });
          return; // Prevents the API call if data exists
        }
      } catch (error) {
        console.error("Error parsing stored user profile:", error);
      }
    }

    // Ensure API is only called once
    let isMounted = true;
    api
      .get("/auth/me")
      .then((response) => {
        if (isMounted) {
          console.log("Fetched profile from API:", response.data);

          if (response.data.profile) {
            setUserProfile(response.data);
            setFormData({
              first_name: response.data.profile.first_name || "",
              last_name: response.data.profile.last_name || "",
              phone_number: response.data.profile.phone_number || "",
              address: response.data.profile.address || "",
              age: response.data.profile.age
                ? String(response.data.profile.age)
                : "",
              gender: response.data.profile.gender || "",
              education_level: response.data.profile.education_level || "",
              employment_status: response.data.profile.employment_status || "",
              household_composition:
                response.data.profile.household_composition || "",
              income: response.data.profile.income
                ? String(response.data.profile.income)
                : "",
            });

            localStorage.setItem("userProfile", JSON.stringify(response.data));
          }
        }
      })
      .catch((error) => {
        console.error("Error fetching user profile from API:", error);
      });

    return () => {
      isMounted = false; // Prevents double API calls
    };
  }, []);

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>
  ) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    const cleanedData = {
      ...formData,
      age: formData.age !== "" ? Number(formData.age) : null,
      income: formData.income !== "" ? Number(formData.income) : null,
    };

    try {
      const response = await api.put("/auth/update-profile", cleanedData);

      // Save updated user profile in localStorage
      localStorage.setItem("userProfile", JSON.stringify(response.data));

      console.log("Updated user profile saved:", response.data);
      alert("Profile updated successfully!");
    } catch (error: any) {
      console.error("API Error:", error.response?.data || error.message);
      alert(
        `Error updating profile: ${
          error.response?.data?.detail || "Unknown error"
        }`
      );
    }
  };

  return (
    <div className="p-6 bg-white shadow-lg rounded-lg flex flex-col md:flex-row w-full max-w-[914px] mx-auto">
      <div className="w-full md:w-1/4 flex flex-col items-center border-b md:border-b-0 md:border-r border-gray-300 pb-4 md:pb-0 md:pr-4">
        {/* User image*/}
        <img
          src={assetUrl("images/default-user.png")}
          alt="User Avatar"
          className="w-24 h-24 rounded-full mb-4"
        />

        {/* Username (Non editable) */}
        <div className="text-center">
          <p className="text-lg font-semibold">{userProfile?.username}</p>
          <p className="text-gray-600 text-sm">{userProfile?.email}</p>
        </div>
      </div>

      {/* Right section*/}
      <div className="w-full md:w-3/4 pl-0 md:pl-6">
        <h2 className="text-2xl font-bold mb-4">Optional User Information</h2>

        {userProfile ? (
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label className="text-sm font-medium text-gray-700">
                  First Name
                </label>
                <input
                  name="first_name"
                  value={formData.first_name}
                  onChange={handleChange}
                  className="w-full p-2 border rounded"
                  pattern="^[A-Za-z]+$" // Allows only letters and spaces
                  title="Only letters (no spaces, numbers, or special characters) are allowed"
                  maxLength={100}
                />
              </div>

              <div>
                <label className="text-sm font-medium text-gray-700">
                  Last Name
                </label>
                <input
                  name="last_name"
                  value={formData.last_name}
                  onChange={handleChange}
                  className="w-full p-2 border rounded"
                  pattern="^[A-Za-z]+$" // Allows only letters and spaces
                  title="Only letters (no spaces, numbers, or special characters) are allowed"
                  maxLength={100}
                />
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label className=" text-sm font-medium text-gray-700">
                  Age
                </label>
                <input
                  name="age"
                  value={formData.age}
                  onChange={handleChange}
                  className="w-full p-2 border rounded"
                  pattern="^(?:[1-9][0-9]?|120)$" // Accepts numbers 1-120
                  title="Only numbers between 1 and 120 are allowed"
                  min="1" // Ensures no negative numbers or zero
                  max="120" // Restricts max value to 120
                />
              </div>

              <div>
                <label className=" text-sm font-medium text-gray-700">
                  Gender
                </label>
                <select
                  name="gender"
                  value={formData.gender}
                  onChange={handleChange}
                  className="w-full p-2 border rounded"
                >
                  <option value="">Select</option>
                  <option value="male">Male</option>
                  <option value="female">Female</option>
                  <option value="other">Other</option>
                </select>
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {/* Phone Number prefix +1 */}
              <div>
                <label className="text-sm font-medium text-gray-700">
                  Phone Number
                </label>
                <div className="flex items-center border rounded-lg overflow-hidden">
                  <span className="px-2 py-1 bg-gray-200 text-gray-700 border-r rounded-full flex items-center justify-center w-8 h-8 text-sm">
                    +1
                  </span>
                  <input
                    type="tel"
                    name="phone_number"
                    value={formData.phone_number}
                    onChange={handleChange}
                    className="w-full p-2 border rounded focus:outline-none"
                    placeholder="(123) 456-7890"
                    pattern="^\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}$"
                    title="Enter a valid U.S. phone number (e.g., (123) 456-7890 or 123-456-7890)"
                    maxLength={14}
                  />
                </div>
              </div>

              {/* Address */}
              <div>
                <label className="text-sm font-medium text-gray-700">
                  Address
                </label>
                <input
                  name="address"
                  value={formData.address}
                  onChange={handleChange}
                  className="w-full p-2 border rounded"
                  placeholder="123 Main St, City, State"
                  maxLength={150}
                />
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {/* Education Level Dropdown */}
              <div>
                <label className="text-sm font-medium text-gray-700">
                  Education Level
                </label>
                <select
                  name="education_level"
                  value={formData.education_level}
                  onChange={handleChange}
                  className="w-full p-2 border rounded bg-white"
                >
                  <option value="">Select</option>
                  <option value="Less than High School">
                    Less than High School
                  </option>
                  <option value="High School Diploma or GED">
                    High School Diploma or GED
                  </option>
                  <option value="Some college">Some college</option>
                  <option value="Associate's Degree (2-year Degree)">
                    Associate's Degree (2-year Degree)
                  </option>
                  <option value="Bachelor's Degree (4-year Degree)">
                    Bachelor's Degree (4-year Degree)
                  </option>
                  <option value="Master's Degree">Master's Degree</option>
                  <option value="Doctorate">Doctorate</option>
                </select>
              </div>

              {/* Employment Status Dropdown */}
              <div>
                <label className="text-sm font-medium text-gray-700">
                  Employment Status
                </label>
                <select
                  name="employment_status"
                  value={formData.employment_status}
                  onChange={handleChange}
                  className="w-full p-2 border rounded bg-white"
                >
                  <option value="">Select</option>
                  <option value="Employed Full-Time">Employed Full-Time</option>
                  <option value="Employed Part-Time">Employed Part-Time</option>
                  <option value="Self-Employed">Self-Employed</option>
                  <option value="Unemployed">Unemployed</option>
                  <option value="Retired">Retired</option>
                  <option value="Student">Student</option>
                  <option value="Other">Other</option>
                </select>
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {/* Household Composition Dropdown */}
              <div className="flex flex-col">
                <label className="text-sm font-medium text-gray-700">
                  Household Composition
                </label>
                <select
                  name="household_composition"
                  value={formData.household_composition}
                  onChange={handleChange}
                  className="w-full p-2 border rounded bg-white"
                >
                  <option value="">Select</option>
                  <option value="Live alone">Live alone</option>
                  <option value="Live with family">Live with family</option>
                  <option value="Live with roommates">
                    Live with roommates
                  </option>
                  <option value="Other">Other</option>
                </select>
              </div>

              {/* Income Input Field with Tooltip */}
              <div className="flex flex-col">
                <label className="text-sm font-medium text-gray-700 flex items-center">
                  Income
                  {/* Tooltip Trigger */}
                  <span className="ml-2 relative group cursor-pointer">
                    <span className="text-gray-500 border border-gray-400 rounded-full px-1 text-xs w-4 h-4 flex items-center justify-center">
                      ?
                    </span>
                    {/* Tooltip Content */}
                    <span className="absolute left-[90%] top-[-120%] w-36 bg-gray-700 text-white text-xs rounded-md p-1 opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none">
                      Approximate yearly income.
                    </span>
                  </span>
                </label>
                <input
                  type="number"
                  name="income"
                  value={formData.income}
                  onChange={(e) =>
                    setFormData({ ...formData, income: e.target.value })
                  }
                  className="w-full p-2 border rounded appearance-none"
                  placeholder="Enter your yearly income"
                  min="5000"
                  max="1000000"
                  step="100"
                />
              </div>
            </div>

            <button
              type="submit"
              className="bg-blue-500 text-white px-4 py-2 rounded-lg hover:bg-blue-600 transition"
            >
              Update Profile
            </button>
          </form>
        ) : (
          <p>Loading profile...</p>
        )}
      </div>
    </div>
  );
};

export default UserProfile;
