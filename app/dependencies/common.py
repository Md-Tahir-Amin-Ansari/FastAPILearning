# from fastapi import Query
# Imports FastAPI's Query helper, which lets you declare metadata and validation rules for URL query parameters.

# async def pagination_params(...) -> dict[str, int]:
# Defines an asynchronous function intended to be injected into API routes using FastAPI's Depends(). It specifies that it will return a dictionary mapping strings to integers.

# skip: int = Query(default=0, ge=0)
# Defines a query parameter named skip (how many records to skip over):

#     int: Automatically converts the incoming string from the URL into an integer (or returns a 422 Unprocessable Entity error if someone passes text like ?skip=abc).

#     default=0: Makes the parameter optional; if omitted from the URL, it defaults to 0.

#     ge=0: Validation rule meaning "greater than or equal to 0"—prevents users from passing negative skip values.

# limit: int = Query(default=10, ge=1, le=100)
# Defines a query parameter named limit (maximum number of records to return):

#     default=10: Defaults to returning 10 items if not specified.

#     ge=1: Must be greater than or equal to 1 (requesting 0 or negative items is invalid).

#     le=100: Must be less than or equal to 100—prevents a user from crashing your server or database by requesting ?limit=10000000.

# return {"skip": skip, "limit": limit}
# Packages the validated integers into a clean dictionary so the route handler can easily pass them to a database query.

from fastapi import Query

async def pagination(
    skip: int = Query(default = 0 , ge=0),
    limit: int =Query(default=10, ge=1, le=100),
) -> dict[str, int]:
    return {"skip":skip, "limit":limit}