This is an Expense Tracker API with JWT authentication and content filtering.

**Tech Stack:**
- Python
- Django
- DjangoRestFramework
- SimpleJWT

**Usage:**
- The client can sign-up to the API with the following request:
`curl -X POST http://localhost:8000/register/ \
-H Content-Type:application/json \
-d '{"username":"admin","password":"admin"}'`

- The client can sign-in using the following request:
`curl -X POST http://localhost:8000/token/ \
-H Content-Type:application/json \
-d '{"username":"admin","password":"admin"}'`

- The client then gets both the access token and the refresh token.
- To interact with the expenses, the client needs to add the access token to the Authorization header as follow:
`curl -X GET http://localhost:8000/expenses \
-H Content-Type:application/json \
-H Authorization: Bearer access_token`

- If the access token is expired, the cline can refresh it by sending the following request:
`curl -X POST http://localhost:8000/token/refresh/ \
-H Content-Type:application/json \
-d '{"refresh":"refresh_token"}'`

- To create a new expense, just send a POST request like so:
`curl -X POST http://localhost:8000/expenses/ \
-H Content-Type:application/json \
-H Authorization: Bearer access_token \
-d '{"amount":decimal,"category":"char"}'`

The client can list,create,update, and delete any expenses. 🖖