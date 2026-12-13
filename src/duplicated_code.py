
def summarize_transactions(transactions, description):
    result = {}
    result["count"] = len(transactions)
    result["total"] = sum(transactions)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(transactions) if transactions else 0
    result["maximum"] = max(transactions) if transactions else 0
    result["positive"] = sum(1 for value in transactions if value > 0)
    result["negative"] = sum(1 for value in transactions if value < 0)
    result["zero"] = sum(1 for value in transactions if value == 0)
    result["double_total"] = result["total"] * 2
    result["description"] = description
    return result


def summarize_sales(sales):
    return summarize_transactions(sales, "Résumé des ventes")


def summarize_purchases(purchases):
    return summarize_transactions(purchases, "Résumé des achats")
