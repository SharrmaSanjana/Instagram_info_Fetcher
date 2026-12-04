# Instagram Info Fetcher

A command-line script that reads public details of Instagram reels and profiles with [Instaloader](https://instaloader.github.io/).

| You give it | It prints |
|---|---|
| A reel address | The profile name and the number of likes |
| A profile address | The profile name and the number of followers |

Several addresses can be given at once, separated by commas.

## Run it

```
pip install instaloader
python reel_and_user_info_fetcher.py
```

When asked, paste one or more addresses:

```
https://www.instagram.com/reel/abc123/, https://www.instagram.com/someuser/
```

Example output:

```
Reel URL: https://www.instagram.com/reel/abc123/
Profile Name: username123
Likes Count: 2500
----------------------------------------
Profile URL: https://www.instagram.com/someuser/
Profile Name: someuser
Followers Count: 1500
----------------------------------------
```

## Notes

- Invalid addresses and private accounts give an error message for that address and the script moves on to the next one.
- Instagram can limit repeated requests. Use it for a few addresses at a time.
- For reels only, see the smaller [insta-reel-info-fetcher](https://github.com/sharmasanjana17/insta-reel-info-fetcher).
