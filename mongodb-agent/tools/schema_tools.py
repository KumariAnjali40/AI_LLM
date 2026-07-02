from langchain.tools import tool


@tool
def get_available_collections():
    """
    Returns available collections.
    """

    return """
    Users:
      _id,name,Email,city

    memo:
      customer_id,status,amount

    products:
      product_name,price
    """