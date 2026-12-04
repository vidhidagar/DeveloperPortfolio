# REST API Summary

## What is a REST API?
A REST (Representational State Transfer) API is a web service interface that allows client applications to request and exchange data with a server over HTTP using standard methods like GET, POST, PUT, and DELETE. Responses are typically returned in lightweight structured formats such as JSON. Because REST APIs are stateless, each request contains all necessary information for the server to process it independently.

## HTTP Status Codes Observed
- **200 (OK):** Indicates that the HTTP request succeeded and the server returned the requested JSON payload (`https://api.github.com/users/vidhidagar` and `https://jsonplaceholder.typicode.com/posts`).
- **404 (Not Found):** Indicates that the requested resource or endpoint does not exist on the server.

## JSON Extraction Breakdown
- `name` / `login`: Extracts the GitHub account display name and username (`vidhidagar`).
- `public_repos`: Extracts the total count of public repositories.
- `followers`: Extracts the current follower count.
- `created_at`: Extracts the account creation timestamp.
