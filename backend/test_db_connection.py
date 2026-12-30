import asyncio

from sqlalchemy import text

from app.db.session import engine


async def test_database_connection():

    try:
        async with engine.connect() as connection:

            result = await connection.execute(
                text("SELECT 1")
            )

            value = result.scalar_one()

            print("Database connection successful!")
            print(f"Test query result: {value}")

    except Exception as error:

        print("Database connection failed!")
        print(f"Error: {error}")

    finally:

        await engine.dispose()


if __name__ == "__main__":

    asyncio.run(test_database_connection())