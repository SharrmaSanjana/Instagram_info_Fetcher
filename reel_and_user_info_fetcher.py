# It Will Show Reels UserName And Likes Count And If User Pasted Profile Url Then Name And No. Of Followers
import instaloader
import re

def fetch_reel_info(reel_url):
    L = instaloader.Instaloader()
    # Extract shortcode from different URL formats, ignoring query parameters
    match = re.search(r'(?:/p/|/reel/|/reels/|/reel/)([^/?]+)', reel_url)
    if not match:
        raise ValueError("Invalid URL format")
    shortcode = match.group(1)
    try:
        post = instaloader.Post.from_shortcode(L.context, shortcode)
    except instaloader.exceptions.BadResponseException:
        raise ValueError("Fetching Post metadata failed. The post might be private or the URL might be incorrect.")
    
    profile_name = post.owner_username
    likes_count = post.likes
    
    return profile_name, likes_count

def fetch_profile_info(profile_url):
    L = instaloader.Instaloader()
    username = re.search(r'instagram\.com/([^/?]+)', profile_url).group(1)
    try:
        profile = instaloader.Profile.from_username(L.context, username)
    except instaloader.exceptions.ProfileNotExistsException:
        raise ValueError("Profile does not exist.")
    
    profile_name = profile.username
    followers_count = profile.followers
    
    return profile_name, followers_count

def main():
    urls = input("Enter URLs separated by commas: ").split(',')
    for url in urls:
        url = url.strip()
        if url:
            try:
                if '/reel/' in url or '/reels/' in url or '/p/' in url:
                    profile_name, likes_count = fetch_reel_info(url)
                    print(f"Reel URL: {url}")
                    print(f"Profile Name: {profile_name}")
                    print(f"Likes Count: {likes_count}")
                else:
                    profile_name, followers_count = fetch_profile_info(url)
                    print(f"Profile URL: {url}")
                    print(f"Profile Name: {profile_name}")
                    print(f"Followers Count: {followers_count}")
            except ValueError as e:
                print(f"Error processing URL {url}: {e}")
            print("-" * 40)

if __name__ == "__main__":
    main()
