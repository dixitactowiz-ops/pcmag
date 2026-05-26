from curl_cffi import requests
import json
from parsel import Selector
from urllib.parse import urljoin

# =========================
# URL
# =========================

url = "https://www.pcmag.com/picks"

# =========================
# HEADERS
# =========================

headers = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "accept-language": "en-US,en;q=0.9",
    "cache-control": "no-cache",
    "pragma": "no-cache",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36",
}

# =========================
# MAIN REQUEST
# =========================

response = requests.get(
    url,
    headers=headers,
    impersonate="chrome136",
    timeout=30,
    verify=False
)

print("STATUS CODE:", response.status_code)

# =========================
# CHECK RESPONSE
# =========================

if response.status_code == 200:

    html = Selector(text=response.text)

    # =========================
    # SAVE MAIN HTML
    # =========================

    with open("finaloutput.html", "w", encoding="utf-8") as f:
        f.write(response.text)

    # =========================
    # GET ALL LINKS
    # =========================

    links = html.xpath(
        "//a[contains(@class,'group mx-auto text-center')]/@href"
    ).getall()

    base_url = "https://www.pcmag.com"

    full_links = [
        urljoin(base_url, link)
        for link in links
    ]

    print("TOTAL LINKS:", len(full_links))

    # =========================
    # FINAL DATA
    # =========================

    all_data = []

    # =========================
    # LOOP PRODUCT PAGES
    # =========================

    for info in full_links:

        print(f"SCRAPING: {info}")

        try:

            response1 = requests.get(
                info,
                headers=headers,
                impersonate="chrome136",
                timeout=30,
                verify=False
            )

            print("PAGE STATUS:", response1.status_code)

            if response1.status_code == 200:

                html1 = Selector(text=response1.text)

                description = html1.xpath(
                    "//script[contains(@type,'application/ld+json') and contains(text(),'ItemList')]/text()"
                ).getall()

                for item in description:

                    try:

                        json_data = json.loads(item)

                        item_list = json_data.get(
                            "itemListElement", []
                        )

                        for product in item_list:

                            # =========================
                            # NAME
                            # =========================

                            name = product.get("name")

                            # =========================
                            # ITEM DATA SAFE HANDLING
                            # =========================

                            item_data = product.get("item", {})

                            if isinstance(item_data, list):
                                item_data = (
                                    item_data[0]
                                    if item_data else {}
                                )

                            # =========================
                            # IMAGE
                            # =========================

                            image_data = item_data.get(
                                "image", []
                            )

                            if (
                                isinstance(image_data, list)
                                and image_data
                            ):
                                image = image_data[0].get("url")
                            else:
                                image = None

                            # =========================
                            # PROS
                            # =========================

                            pros = [
                                pro.get("name")
                                for pro in item_data.get(
                                    "review", {}
                                )
                                .get("positiveNotes", {})
                                .get("itemListElement", [])
                            ]

                            # =========================
                            # CONS
                            # =========================

                            cons = [
                                con.get("name")
                                for con in item_data.get(
                                    "review", {}
                                )
                                .get("negativeNotes", {})
                                .get("itemListElement", [])
                            ]

                            # =========================
                            # FINAL PRODUCT DATA
                            # =========================

                            product_data = {
                                "name": name,
                                "image": image,
                                "pros": pros,
                                "cons": cons,
                                "source_url": info
                            }

                            all_data.append(product_data)

                    except Exception as e:
                        print("JSON ERROR:", e)

            else:
                print(f"FAILED PAGE: {info}")

        except Exception as e:
            print("REQUEST ERROR:", e)

    # =========================
    # SAVE JSON
    # =========================

    with open(
        "test1.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            all_data,
            f,
            indent=4,
            ensure_ascii=False
        )

    print("DATA SAVED SUCCESSFULLY")

else:
    print("NOT CONNECTED")
    print(response.text[:1000])