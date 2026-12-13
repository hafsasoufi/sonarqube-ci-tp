
def summarize_transactions(transactions):
    return {
        "count": len(transactions),
        "total": sum(transactions),
        "average": sum(transactions) / max(1, len(transactions)),
        "minimum": min(transactions) if transactions else 0,
        "maximum": max(transactions) if transactions else 0,
    }


def summarize_sales(sales):
    return summarize_transactions(sales)


def summarize_purchases(purchases):
    return summarize_transactions(purchases)
