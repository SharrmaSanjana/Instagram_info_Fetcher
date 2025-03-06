Instagram Reel and Profile Information Fetcher
This Python script uses the instaloader library to fetch details about Instagram reels and user profiles. It retrieves information such as the username, likes count for reels, and the number of followers for user profiles. This script works with URLs provided by the user and can handle different URL formats.

Features
Reel Information: Fetches the profile name and likes count for an Instagram reel.
Profile Information: Fetches the profile name and the number of followers for an Instagram user profile.
Multiple URL Support: The script allows you to input multiple URLs separated by commas and processes each one.
Requirements
Python 3.x
instaloader library
Install Required Libraries
Before running the script, you need to install the required libraries. You can do this using pip:

bash
Copy
pip install instaloader
How to Use
Clone or download this repository.

Open a terminal/command prompt and navigate to the directory where the script is saved.

Run the script:

bash
Copy
python script_name.py
Replace script_name.py with the actual name of your Python script.

When prompted, input Instagram URLs (either for a profile or reel) separated by commas.

Example input:

ruby
Copy
https://www.instagram.com/reel/abc123/, https://www.instagram.com/user/profile/
The script will output:

For Reels: Profile name and the number of likes.
For Profiles: Profile name and the number of followers.
Example output:

yaml
Copy
Reel URL: https://www.instagram.com/reel/abc123/
Profile Name: username123
Likes Count: 2500
----------------------------------------
Profile URL: https://www.instagram.com/user/profile/
Profile Name: userprofile
Followers Count: 1500
----------------------------------------
Error Handling
Invalid URL Format: If the URL format is incorrect, the script will display an error message.
Private Account or Incorrect URL: If the post or profile is private, or if the URL is incorrect, the script will notify you.
Profile Does Not Exist: If the profile URL doesn't point to an existing profile, the script will display an error message.
License
This project is licensed under the MIT License - see the LICENSE file for details.

