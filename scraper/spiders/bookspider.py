import scrapy


class BookspiderSpider(scrapy.Spider):
    name = "bookspider"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com"]

    custom_settings = {
        "DOWNLOAD_DELAY": 0.5,
        "AUTOTHROTTLE_ENABLED": True,
        "RETRY_TIMES": 3,
    }

    RATINGS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

    def parse(self, response):
        for link in response.css("article.product_pod h3 a::attr(href)").getall():
            yield response.follow(link, callback=self.parse_book)

        nextpage = response.css("li.next a::attr(href)").get()
        if nextpage is not None:
            yield response.follow(nextpage, callback=self.parse)

    def parse_book(self, response):
        rating_class = response.css("p.star-rating::attr(class)").get()
        rating = self.RATINGS.get(rating_class.split()[-1]) if rating_class else None

        product_info = {}
        for row in response.css("table.table-striped tr"):
            product_info[row.css("th::text").get()] = row.css("td::text").get()

        yield {
            "name": response.css("h1::text").get(),
            "price": response.css(".price_color::text").get(),
            "rating": rating,
            "description": " ".join(response.css("#product_description + p::text").getall()),
            "product_information": product_info,
        }