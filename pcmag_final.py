from curl_cffi import requests
from parsel import Selector
import json
import time

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'pragma': 'no-cache',
    'priority': 'u=0, i',
    'referer': 'https://www.pcmag.com/picks',
    'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
    # 'cookie': 'geoCC=IN; OTGPPConsent=DBABLA~BVQqAAAAAACA.QA; usprivacy=1YNY; fu=1; _ga=GA1.1.79893859.1779773655; _li_dcdm_c=.pcmag.com; _lc2_fpi=c90a6c2b5223--01kshcdjejfk6jmpsgs3p23w1q; _lc2_fpi_meta=%7B%22w%22%3A1779773655507%7D; _lr_retry_request=true; _lr_env_src_ats=false; zd_session_id=0bc74975-0fb1-43f6-b0b1-8cc3e29adb55; _cb=B_QNFADUvDcpBvv8KL; pbjs-unifiedid_cst=oCcTmg%3D%3D; _fbp=fb.1.1779773656139.501198071288277157; _pin_unauth=dWlkPVpHSTRaRE0zTW1JdE1Ea3haQzAwTVRBNExXRTRZell0TldWaE5EQXhNREZqTjJSbQ; h_zdbb=eba8933276c74996b19b411687ccb528; zdbb_fb_id=1; lrswap=1; fpid=eba8933276c74996b19b411687ccb528; zdconsent=optin; OptanonAlertBoxClosed=2026-05-26T05:34:18.881Z; _cb_svref=external; __gads=ID=56078ee9416e8d66:T=1779773655:RT=1779775390:S=ALNI_MZz7gWrVCCCBOg2mA1rH44-caF2Fg; __gpi=UID=000014325f6d10fa:T=1779773655:RT=1779775390:S=ALNI_MZMejl6NBn1MoDd4eGoEvshNMAewA; __eoi=ID=b5d28d1132bf0f28:T=1779773655:RT=1779775390:S=AA-AfjY377xdpDUsnKlXWQ3Gf5Hv; bounceClientVisit1166v=N4IgNgDiBcIBYBcEQM4FIDMBBNAmAYnvgO6kB0EAxgLYCGA5mZQPbVEQCWlA1iiADQgATjBACQKBLQQBTGKAAmMgG5cZAfQ4LRAFgCcegOwBWAGym9uUwAYAjOePXD98fQUQR0AGa0wKGYKUtChgMD5+ASAArnzevv6CSqqUctCgAEZCzMT+niAAwnBZ1HKCyjJCKBzMAHaitjoAHGTWLS3iEGDSXsxC1KIA6hw1Ctl8iSpq6ggAnhCpIEoo3AjMUIKZtCOi4sQy6aoyxGHxMgC+gjXM6tzDMlWxCEJRkUIyAI4vktPM3DJ1sDMGD0tB0phkhgUpmMehkoMMTUoXmh6UMemMtEamPSCgwtnSxlsuD0lEMKR8EIw1gUlFwChxwIhXn22kE1GY6Q4YFS4QSIFUUFgOmMZFsDTI0NFeNcMmY8hALCiNSeM1EAEkAHLiABeHEFIAwjWsxsaHWYkl86hYSlEhuN1lNgQ4s1EWDgJQUtHStFZCtqCDuyqtzBtsCwAGVxG96NUASAAOIAKSjMhjtXUNVoJVE8aiACtaEJpOJFcqhDMM1mFmqRhxaCXmEqVcHQyBNQ2m+WWzIMOqNQARcSFuHdnaJOij6DWNkyJ7Xa2pafgaTOqKh3AYQRgWoxhBr1KGXASi4gZheLxqE4RQQoFBeZQIGBLhAA2yGNHv4zA3CCVZ-GoAGocFUCBqtosBvh+hgYNC0GNMYOi2NY4iqCBaqDhB75GNBsGGghSEgGcZxAA; _v__chartbeat3=D2etOPB-KxvzCt8q2V; _rdt_uuid=1779775404589.61748a31-5c52-4015-b81c-366707f0ebb9; OptanonConsent=isGpcEnabled=0&datestamp=Tue+May+26+2026+11%3A39%3A36+GMT%2B0530+(India+Standard+Time)&version=202604.2.0&browserGpcFlag=0&isDntEnabled=0&isIABGlobal=false&genVendors=&consentId=aa92d8b4-f55d-470c-9228-2577d0718feb&interactionCount=1&isAnonUser=1&prevHadToken=0&landingPath=NotLandingPage&GPPCookiesCount=1&gppSid=7&groups=C0001%3A1%2CC0003%3A1%2CC0002%3A1%2CC0004%3A1%2COSSTA_BG%3A1&fclco=&intType=1&crTime=1779773659858&geolocation=IN%3BGJ&AwaitingReconsent=false; _chartbeat2=.1779773655789.1779775777531.1.DHmrOrClbnlJIQ7qdB0csgtDLydMr.3; zpack=eyJ6ZGJiIjoiZWJhODkzMzI3NmM3NDk5NmIxOWI0MTE2ODdjY2I1MjgiLCJmcGlkIjoiZWJhODkzMzI3NmM3NDk5NmIxOWI0MTE2ODdjY2I1MjgiLCJwcGlkIjoiZWJhODkzMzI3NmM3NDk5NmIxOWI0MTE2ODdjY2I1MjgiLCJ1ZV9tMnMiOiIiLCJsY2xfaWQiOiJmYi4xLjE3Nzk3NzM2NTYxMzkuNTAxMTk4MDcxMjg4Mjc3MTU3IiwibG9jIjoiaHR0cHM6Ly93d3cucGNtYWcuY29tL3BpY2tzL3RoZS1iZXN0LWxhcHRvcHMiLCJwdl9pZCI6IjY2NjVlNzNjLTljNGYtNDFkNS1iOTk4LWUxYTJiYTViYzk0MyIsInNlc3NfaWQiOiIwYmM3NDk3NS0wZmIxLTQzZjYtYjBiMS04Y2MzZTI5YWRiNTUifQ==; pbjs-unifiedid=%7B%22TDID%22%3A%22267dd09b-f046-415f-838f-1bf99a196eb8%22%2C%22TDID_LOOKUP%22%3A%22TRUE%22%2C%22TDID_CREATED_AT%22%3A%222026-04-26T06%3A09%3A37%22%7D; pbjs-unifiedid_last=Tue%2C%2026%20May%202026%2006%3A09%3A37%20GMT; _chartbeat5=126|441|%2Fpicks|https%3A%2F%2Fwww.pcmag.com%2Fpicks%2Fthe-best-wireless-routers|CKg0DTDysFPTCWyExfCHJvxuF5utv||c|ahAv8DMCrulDghUdXCe9rImCY_Rcf|pcmag.com||; _ga_2Y85WP1X8R=GS2.1.s1779773655$o1$g1$t1779776018$j60$l0$h0',
}

response = requests.get('https://www.pcmag.com/picks', impersonate="chrome120", headers=headers)

base_url = "https://www.pcmag.com"

print(response.status_code)

all_data = []

if response.status_code == 200:

    sel = Selector(text=response.text)

    categories = sel.xpath('//section[@id="featured-sections"]//a')

    category_links = []

    for cat in categories:

        title = cat.xpath(".//text()").get()

        link = cat.xpath("./@href").get()

        if link:

            full_link = base_url + link

            category_links.append({"category_name": title.strip() if title else None,"category_url": full_link})
    unique_links = []
    seen = set()

    for item in category_links:
        if item["category_url"] not in seen:
            seen.add(item["category_url"])
            unique_links.append(item)

    print(f"Total Categories: {len(unique_links)}")

    for category in unique_links:

        print(f"\nScraping Category: {category['category_name']}")
        print(category["category_url"])
        try:
            product_response = requests.get(category["category_url"],impersonate="chrome120",headers=headers)

            if product_response.status_code != 200:
                continue

            product_sel = Selector(text=product_response.text)

            scripts = product_sel.xpath('//script[@type="application/ld+json"]/text()').getall()

            for script in scripts:
                try:
                    data = json.loads(script)

                    if data.get("@type") == "ItemList":
                        products = data.get("itemListElement", [])
                        for prod in products:
                            item = prod.get("item", [{}])[0]
                            review = item.get("review", {})
                            offers = item.get("offers", {})
                            brand = item.get("brand", {})

                            price = None
                            currency = None

                            if offers.get("@type") == "Offer":

                                price = offers.get("price")
                                currency = offers.get("priceCurrency")

                            elif offers.get("@type") == "AggregateOffer":

                                price = offers.get("lowPrice")
                                currency = offers.get("priceCurrency")
                            specs = {}
                            for spec in item.get("additionalProperty", []):

                                specs[spec.get("name")] = spec.get("value")

                            product_data = {

                                "category_name": category["category_name"],
                                "category_url": category["category_url"],
                                "position": prod.get("position"),
                                "product_name": item.get("name"),
                                "product_url": item.get("url"),
                                "brand": brand.get("name"),
                                "rating": review.get("reviewRating", {}).get("ratingValue"),
                                "price": price,
                                "currency": currency,
                                "positive_notes": [x.get("name")for x in review.get("positiveNotes", {}).get("itemListElement", [])],

                                "negative_notes": [
                                    x.get("name")
                                    for x in review.get("negativeNotes", {}).get("itemListElement", [])],
                                "specifications": specs
                            }
                            all_data.append(product_data)

                except Exception as e:
                    print("JSON Error:", e)

            time.sleep(1)

        except Exception as e:
            print("Category Error:", e)

with open("pcmag_all_products.json", "w", encoding="utf-8") as f:
    json.dump(all_data,f,indent=4,ensure_ascii=False)

print(f"\nTotal Products: {len(all_data)}")
print("Saved Successfully")