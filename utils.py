
import json

products = {
    "SmartX Pro Phone": {
        "category": "Phones",
        "price": "$999",
        "warranty": "1 year",
        "features": [
            "AI Camera",
            "128GB Storage",
            "5G Support"
        ]
    },

    "FotoSnap Camera": {
        "category": "Cameras",
        "price": "$799",
        "warranty": "2 years",
        "features": [
            "Professional DSLR",
            "24MP Lens",
            "4K Video Recording"
        ]
    },

    "CineView TV": {
        "category": "TVs",
        "price": "$1200",
        "warranty": "3 years",
        "features": [
            "4K Ultra HD",
            "Smart TV",
            "Dolby Audio"
        ]
    }
}


def get_products_and_category():

    categories = {}

    for product_name, info in products.items():

        category = info["category"]

        if category not in categories:
            categories[category] = []

        categories[category].append(product_name)

    return categories


def find_category_and_product_only(user_input, categories):

    user_input = user_input.lower()

    found_items = []

    for category, product_list in categories.items():

        if category.lower() in user_input:
            found_items.extend(product_list)

        for product in product_list:

            if product.lower().split()[0] in user_input:
                found_items.append(product)

    return json.dumps(list(set(found_items)))


def read_string_to_list(input_string):

    return json.loads(input_string)


def generate_output_string(product_list):

    output = []

    for product in product_list:

        if product in products:

            info = products[product]

            product_info = f'''
Product: {product}
Category: {info["category"]}
Price: {info["price"]}
Warranty: {info["warranty"]}
Features: {", ".join(info["features"])}
'''

            output.append(product_info)

    return "\n".join(output)
