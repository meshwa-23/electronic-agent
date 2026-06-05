from rag import rag_search
from tools import *
import os

print("AGENT LOADED FROM:")
print(os.path.abspath(__file__))


def run_agent(query):

    q = query.lower()

    # Stock Check
    if "stock" in q:

        product = (
            q.replace("check stock of", "")
             .replace("stock of", "")
             .replace("stock", "")
             .strip()
        )

        return check_stock(product)

    # Quote Generation
    elif "quote" in q:

        product = (
            q.replace("quote for", "")
             .replace("quote", "")
             .strip()
        )

        return generate_quote(product)

    # Product Search
    elif "laptop" in q:
        return search_product("Laptop")

    elif "mobile" in q:
        return search_product("Mobile")

    elif "tv" in q:
        return search_product("TV")

    # RAG Search
    else:
        return rag_search(query)