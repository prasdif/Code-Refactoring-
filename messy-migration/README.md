# Code Refactoring 

# What I noticed right away:
The original code worked, but everything was packed into a single file with very little structure. It didn’t have much error handling, and things like edge cases or unexpected input weren’t really considered.

# Changes I made (and why):
I cleaned up the code to make it easier to read and maintain. I added proper checks for invalid URLs and gave better feedback when something goes wrong. The short code generation now avoids duplicates more reliably. I also made sure the API responses are more consistent and user-friendly.

# Assumptions and trade-offs:
I assumed this was a simple, demo-level project, so I kept the in-memory storage instead of adding a full database. That means the data gets wiped if the app restarts—but it keeps things light and easy to test. I also didn’t add any user authentication or fancy features, since they weren’t required.

# If I had more time:
I’d add a database so URLs are saved permanently. I’d also write proper unit tests to catch bugs early. Down the road, it would be grat to add features like link expiration, stats on how many times a link was clicked, and maybe even a little front-end UI to make it more user-friendly.