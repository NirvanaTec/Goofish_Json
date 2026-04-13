import json

with open(r"context.json", "r", encoding="utf-8") as f:
    data = json.load(f)

results = []
for entry in data["data"]["resultList"]:
    itemId = None
    try:
        dataItem = entry["data"]["item"]

        if "similar" in dataItem:
            item = dataItem["similar"]
        else:
            item = dataItem["main"]

        itemId = item["clickParam"]["args"]["item_id"]

        exContent = item["exContent"]

        if "searchSimilarInfo" in exContent:
            title = exContent["searchSimilarInfo"]
        else:
            title = exContent

        results.append({
            "price": item["clickParam"]["args"]["price"],
            "item_id": itemId,
            "title": title["title"]
        })
    except (KeyError, TypeError) as e:
        print(f"error: {itemId or 'unknown'}, {e}")
        continue

if len(results) > 0:
    with open(r"output.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

print(f"done, 共 {len(results)} 条")
