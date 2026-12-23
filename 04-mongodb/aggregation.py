from connection import tasks_collection

# Count completed and pending tasks using an aggregation pipeline.
pipeline = [
    {"$group": {
        "_id": "$completed",
        "count": {"$sum": 1},
    }},
    {"$sort": {"_id": 1}},
]
for row in tasks_collection.aggregate(pipeline):
    print(row)
