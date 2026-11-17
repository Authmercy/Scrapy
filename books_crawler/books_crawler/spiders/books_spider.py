
import scrapy


class BooksSpider(scrapy.Spider):
    # Nom utilisé pour lancer le spider
    name = "books"

    # Première page à visiter
    start_urls = [
        "https://books.toscrape.com/"
    ]

    # Limite maximale de pages à parcourir
    max_pages = 3

    # Compteur de pages parcourues
    pages_crawled = 0

    def parse(self, response):
        print("\nPage visitée :", response.url)

        # Sélectionner tous les blocs contenant un livre
        books = response.css("article.product_pod")
        print("Nombre de livres trouvés :", len(books))

        # Parcourir les livres de la page actuelle
        for book in books:

            # Extraire le titre
            title = book.css(
                "h3 a::attr(title)"
            ).get()

            # Extraire le prix
            price = book.css(
                "p.price_color::text"
            ).get()

            # Extraire la disponibilité
            availability = book.css(
                "p.instock.availability::text"
            ).get()

            # Récupérer la classe CSS contenant la note
            rating_class = book.css(
                "p.star-rating::attr(class)"
            ).get()

            # Extraire la note : One, Two, Three, Four ou Five
            rating = (
                rating_class.split()[-1]
                if rating_class
                else None
            )

            # Récupérer le lien de la fiche produit
            product_url = book.css(
                "h3 a::attr(href)"
            ).get()

            # Récupérer le lien de l'image
            image_url = book.css(
                "div.image_container img::attr(src)"
            ).get()

            # Transmettre les données extraites au moteur Scrapy
            yield {
                "title": title,
                "price": price,
                "availability": (
                    availability.strip()
                    if availability
                    else None
                ),
                "rating": rating,
                "product_url": (
                    response.urljoin(product_url)
                    if product_url
                    else None
                ),
                "image_url": (
                    response.urljoin(image_url)
                    if image_url
                    else None
                ),
                "page_url": response.url
            }

        # -----------------------------------------
        # PAGINATION
        # -----------------------------------------

        # Incrémenter le compteur de pages traitées
        self.pages_crawled += 1

        print(
            f"Pages parcourues : "
            f"{self.pages_crawled}/{self.max_pages}"
        )

        # Rechercher le lien vers la page suivante
        next_page = response.css(
            "li.next a::attr(href)"
        ).get()

        # Vérifier qu'une page suivante existe
        # et que la limite maximale n'est pas atteinte
        if next_page and self.pages_crawled < self.max_pages:

            print("Navigation vers la page suivante...")

            # Envoyer une nouvelle requête vers la page suivante
            yield response.follow(
                next_page,
                callback=self.parse
            )

        else:
            print("Fin du crawling.")
