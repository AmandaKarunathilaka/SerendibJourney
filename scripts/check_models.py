import asyncio
from datetime import date, timedelta

from pydantic import ValidationError

from serendib.db import get_db
from serendib.models import TripRequest, new_id


def sample_request(**overrides) -> TripRequest:
    start = date.today() + timedelta(days=30)
    data = dict(
        customer_name="Kenji Tanaka",
        customer_email="kenji@example.com",
        origin_city="Tokyo",
        destinations=["Colombo", "Kandy", "Ella"],
        start_date=start,
        end_date=start + timedelta(days=7),
        adults=2,
        children=0,
        budget_usd=3500,
        hotel_style="mid-range",
        interests=["culture", "tea plantations", "hiking"],
        dietary_needs=None,
        notes=None,
    )
    data.update(overrides)
    return TripRequest(**data)


async def main():
    # 1. Valid request
    req = sample_request()
    print("✅ Valid request:\n", req.model_dump_json(indent=2))

    # 2. Invalid request: the validator must stop it
    try:
        sample_request(end_date=date.today())
    except ValidationError as e:
        print("✅ Bad dates rejected:", e.errors()[0]["msg"])

    # 3. Save to MongoDB and read back
    db = get_db()
    trip_id = new_id("TRIP")
    doc = req.model_dump(mode="json") | {"trip_id": trip_id}
    await db.trip_requests.insert_one(doc)

    saved = await db.trip_requests.find_one({"trip_id": trip_id})
    restored = TripRequest.model_validate(saved)
    print(f"✅ Round-trip OK for {trip_id}: {restored.customer_name}, {restored.destinations}")

    # 4. Clean up the test document
    await db.trip_requests.delete_one({"trip_id": trip_id})


if __name__ == "__main__":
    asyncio.run(main())