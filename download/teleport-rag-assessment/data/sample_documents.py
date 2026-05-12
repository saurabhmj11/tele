"""Sample documents for RAG ingestion, derived from CSV datasets."""

from src.storage import Document

SAMPLE_DOCUMENTS: list[Document] = [
    Document(
        text="Goroka Airport (IATA: GKA) is located in Goroka, Papua New Guinea.",
        doc_id="airport_0",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Goroka Airport"},
    ),
    Document(
        text="Norman Wells Airport (IATA: YVQ) is located in Norman Wells, Canada.",
        doc_id="airport_1",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Norman Wells Airport"},
    ),
    Document(
        text="Liège Airport (IATA: LGG) is located in Liege, Belgium.",
        doc_id="airport_2",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Liège Airport"},
    ),
    Document(
        text="Varkaus Airport (IATA: VRK) is located in Varkaus, Finland.",
        doc_id="airport_3",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Varkaus Airport"},
    ),
    Document(
        text="Skrydstrup Air Base (IATA: SKS) is located in Skrydstrup, Denmark.",
        doc_id="airport_4",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Skrydstrup Air Base"},
    ),
    Document(
        text="Büchel Air Base is located in Buechel, Germany.",
        doc_id="airport_5",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Büchel Air Base"},
    ),
    Document(
        text="Fianarantsoa Airport (IATA: WFI) is located in Fianarantsoa, Madagascar.",
        doc_id="airport_6",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Fianarantsoa Airport"},
    ),
    Document(
        text="Atar International Airport (IATA: ATR) is located in Atar, Mauritania.",
        doc_id="airport_7",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Atar International Airport"},
    ),
    Document(
        text="Le Touquet-Côte d'Opale Airport (IATA: LTQ) is located in Le Tourquet, France.",
        doc_id="airport_8",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Le Touquet-Côte d'Opale Airport"},
    ),
    Document(
        text="Lanvéoc-Poulmic Air Base is located in Lanvedoc, France.",
        doc_id="airport_9",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Lanvéoc-Poulmic Air Base"},
    ),
    Document(
        text="Slovenj Gradec Airport is located in Slovenj Gradec, Slovenia.",
        doc_id="airport_10",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Slovenj Gradec Airport"},
    ),
    Document(
        text="Skopje Alexander the Great Airport (IATA: SKP) is located in Skopje, Macedonia.",
        doc_id="airport_11",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Skopje Alexander the Great Airport"},
    ),
    Document(
        text="Toussaint Louverture International Airport (IATA: PAP) is located in Port-au-prince, Haiti.",
        doc_id="airport_12",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Toussaint Louverture International Airport"},
    ),
    Document(
        text="Abha Regional Airport (IATA: AHB) is located in Abha, Saudi Arabia.",
        doc_id="airport_13",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Abha Regional Airport"},
    ),
    Document(
        text="Damascus International Airport (IATA: DAM) is located in Damascus, Syria.",
        doc_id="airport_14",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Damascus International Airport"},
    ),
    Document(
        text="Loakan Airport (IATA: BAG) is located in Baguio, Philippines.",
        doc_id="airport_15",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Loakan Airport"},
    ),
    Document(
        text="Lauro Carneiro de Loyola Airport (IATA: JOI) is located in Joinville, Brazil.",
        doc_id="airport_16",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Lauro Carneiro de Loyola Airport"},
    ),
    Document(
        text="Puerto Bolívar Airport is located in Puerto Bolivar, Colombia.",
        doc_id="airport_17",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Puerto Bolívar Airport"},
    ),
    Document(
        text="Clayton J Lloyd International Airport (IATA: AXA) is located in The Valley, Anguilla.",
        doc_id="airport_18",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Clayton J Lloyd International Airport"},
    ),
    Document(
        text="Shah Amanat International Airport (IATA: CGP) is located in Chittagong, Bangladesh.",
        doc_id="airport_19",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Shah Amanat International Airport"},
    ),
    Document(
        text="Wamena Airport (IATA: WMX) is located in Wamena, Indonesia.",
        doc_id="airport_20",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Wamena Airport"},
    ),
    Document(
        text="Wainwright Air Station is located in Fort Wainwright, United States.",
        doc_id="airport_21",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Wainwright Air Station"},
    ),
    Document(
        text="William P Hobby Airport (IATA: HOU) is located in Houston, United States.",
        doc_id="airport_22",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "William P Hobby Airport"},
    ),
    Document(
        text="Columbia Regional Airport (IATA: COU) is located in Columbia, United States.",
        doc_id="airport_23",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Columbia Regional Airport"},
    ),
    Document(
        text="Casper-Natrona County International Airport (IATA: CPR) is located in Casper, United States.",
        doc_id="airport_24",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Casper-Natrona County International Airport"},
    ),
    Document(
        text="Decatur Airport (IATA: DEC) is located in Decatur, United States.",
        doc_id="airport_25",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Decatur Airport"},
    ),
    Document(
        text="Missoula International Airport (IATA: MSO) is located in Missoula, United States.",
        doc_id="airport_26",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Missoula International Airport"},
    ),
    Document(
        text="Buka Airport (IATA: BUA) is located in Buka Island, Papua New Guinea.",
        doc_id="airport_27",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Buka Airport"},
    ),
    Document(
        text="Sindal Airport (IATA: CNL) is located in Sindal, Denmark.",
        doc_id="airport_28",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Sindal Airport"},
    ),
    Document(
        text="Jamestown Regional Airport (IATA: JMS) is located in Jamestown, United States.",
        doc_id="airport_29",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Jamestown Regional Airport"},
    ),
    Document(
        text="Dawadmi Domestic Airport is located in Dawadmi, Saudi Arabia.",
        doc_id="airport_30",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Dawadmi Domestic Airport"},
    ),
    Document(
        text="Kryvyi Rih International Airport (IATA: KWG) is located in Krivoy Rog, Ukraine.",
        doc_id="airport_31",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Kryvyi Rih International Airport"},
    ),
    Document(
        text="Devonport Airport (IATA: DPO) is located in Devonport, Australia.",
        doc_id="airport_32",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Devonport Airport"},
    ),
    Document(
        text="Los Roques Airport (IATA: LRV) is located in Los Roques, Venezuela.",
        doc_id="airport_33",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Los Roques Airport"},
    ),
    Document(
        text="Marquette Airport is located in Marquette, United States.",
        doc_id="airport_34",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Marquette Airport"},
    ),
    Document(
        text="Canyonlands Field (IATA: CNY) is located in Moab, United States.",
        doc_id="airport_35",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Canyonlands Field"},
    ),
    Document(
        text="Kabalebo Airport is located in Kabalebo, Suriname.",
        doc_id="airport_36",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Kabalebo Airport"},
    ),
    Document(
        text="Amakusa Airport (IATA: AXJ) is located in Amakusa, Japan.",
        doc_id="airport_37",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Amakusa Airport"},
    ),
    Document(
        text="Hunt Field (IATA: LND) is located in Lindau, Germany.",
        doc_id="airport_38",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Hunt Field"},
    ),
    Document(
        text="Bad Dürkheim Airport is located in Bad Duerkheim, Germany.",
        doc_id="airport_39",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Bad Dürkheim Airport"},
    ),
    Document(
        text="Manitouwadge Airport (IATA: YMG) is located in Manitouwadge, Canada.",
        doc_id="airport_40",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Manitouwadge Airport"},
    ),
    Document(
        text="Akeno Airport is located in Akeno, Japan.",
        doc_id="airport_41",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Akeno Airport"},
    ),
    Document(
        text="Chinchilla Airport (IATA: CCL) is located in Chinchilla, Australia.",
        doc_id="airport_42",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Chinchilla Airport"},
    ),
    Document(
        text="Weedon Field (IATA: EUF) is located in Eufala, United States.",
        doc_id="airport_43",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Weedon Field"},
    ),
    Document(
        text="Perry Houston County Airport is located in Perry, United States.",
        doc_id="airport_44",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Perry Houston County Airport"},
    ),
    Document(
        text="Umberto Modiano Airport (IATA: BZC) is located in Buzios, Brazil.",
        doc_id="airport_45",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Umberto Modiano Airport"},
    ),
    Document(
        text="Jūrmala Airport is located in Tukums, Latvia.",
        doc_id="airport_46",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Jūrmala Airport"},
    ),
    Document(
        text="Belaya Gora Airport (IATA: BGN) is located in , Russia.",
        doc_id="airport_47",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Belaya Gora Airport"},
    ),
    Document(
        text="Bulolo Airport (IATA: BUL) is located in Bulolo, Papua New Guinea.",
        doc_id="airport_48",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Bulolo Airport"},
    ),
    Document(
        text="Ust-Kuyga Airport (IATA: UKG) is located in Ust-Kuyga, Russia.",
        doc_id="airport_49",
        metadata={"topic": "airport", "source": "airport_dataset", "name": "Ust-Kuyga Airport"},
    ),
    Document(
        text="Coffee Shop 732 is a restaurant located Near Gate B12 in Terminal 3 . Serving American cuisine.  Hours: Daily 7:00 am - 10:00 pm.",
        doc_id="amenity_0",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Coffee Shop 732"},
    ),
    Document(
        text="Electronics Store 145 is a shop located Near Gate B10 in Terminal 2 . Selling electronics.  Hours: Daily 9:00 am - 7:00 pm.",
        doc_id="amenity_1",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Electronics Store 145"},
    ),
    Document(
        text="ATM is a facility located Near Gate A9 in Terminal 1  Hours: 24/7.",
        doc_id="amenity_2",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "ATM"},
    ),
    Document(
        text="Clothing Store 487 is a shop located Near Gate A19 in Terminal 4 . Selling clothing.  Hours: Daily 9:00 am - 9:00 pm.",
        doc_id="amenity_3",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Clothing Store 487"},
    ),
    Document(
        text="Bar & Grill 916 is a restaurant located Near Gate C8 in Terminal 2 . Serving Mexican cuisine.  Hours: Daily 11:00 am - 11:00 pm.",
        doc_id="amenity_4",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Bar & Grill 916"},
    ),
    Document(
        text="Information Center is a facility located Main Information Desk in All Terminals  Hours: 24/7.",
        doc_id="amenity_5",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Information Center"},
    ),
    Document(
        text="Restroom is a facility located Near Gate B15 in Terminal 3  Hours: 24/7.",
        doc_id="amenity_6",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Restroom"},
    ),
    Document(
        text="Currency Exchange is a facility located International Arrivals Hall in All Terminals  Hours: Daily 8:00 am - 10:00 pm.",
        doc_id="amenity_7",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Currency Exchange"},
    ),
    Document(
        text="Fast Food 241 is a restaurant located Near Gate C3 in Terminal 1 . Serving American cuisine.  Hours: Daily 7:00 am - 11:00 pm.",
        doc_id="amenity_8",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Fast Food 241"},
    ),
    Document(
        text="Hawaii Coffee Store is a restaurant located Near Gate E2 in Terminal 3 . Serving authentic hawaiian coffee.  Hours: Daily 7:00 am - 11:00 pm.",
        doc_id="amenity_9",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Hawaii Coffee Store"},
    ),
    Document(
        text="Travel Essentials Store 352 is a shop located Near Gate D17 in Terminal 4 . Selling travel essentials.  Hours: Daily 9:00 am - 9:00 pm.",
        doc_id="amenity_10",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Travel Essentials Store 352"},
    ),
    Document(
        text="Sit-Down Restaurant 563 is a restaurant located Near Gate D14 in Terminal 3 . Serving Italian cuisine.  Hours: Daily 11:00 am - 9:00 pm.",
        doc_id="amenity_11",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Sit-Down Restaurant 563"},
    ),
    Document(
        text="Shop 971 is a shop located Near Gate D7 in Terminal 2 . Selling clothing.  Hours: Daily 9:00 am - 7:00 pm.",
        doc_id="amenity_12",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Shop 971"},
    ),
    Document(
        text="Restroom is a facility located Near Gate B5 in Terminal 1  Hours: 24/7.",
        doc_id="amenity_13",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Restroom"},
    ),
    Document(
        text="Coffee Shop 829 is a restaurant located Near Gate B11 in Terminal 2 . Serving American cuisine.  Hours: Daily 7:00 am - 10:00 pm.",
        doc_id="amenity_14",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Coffee Shop 829"},
    ),
    Document(
        text="Electronics Store 642 is a shop located Near Gate B4 in Terminal 1 . Selling electronics.  Hours: Daily 9:00 am - 7:00 pm.",
        doc_id="amenity_15",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Electronics Store 642"},
    ),
    Document(
        text="Clothing Store 193 is a shop located Near Gate D2 in Terminal 1 . Selling clothing.  Hours: Daily 9:00 am - 9:00 pm.",
        doc_id="amenity_16",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Clothing Store 193"},
    ),
    Document(
        text="Bar & Grill 301 is a restaurant located Near Gate E6 in Terminal 2 . Serving Asian cuisine.  Hours: Daily 11:00 am - 11:00 pm.",
        doc_id="amenity_17",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Bar & Grill 301"},
    ),
    Document(
        text="Information Center is a facility located Main Information Desk in All Terminals  Hours: 24/7.",
        doc_id="amenity_18",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Information Center"},
    ),
    Document(
        text="Restroom is a facility located Near Gate B1 in Terminal 1  Hours: 24/7.",
        doc_id="amenity_19",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Restroom"},
    ),
    Document(
        text="Currency Exchange is a facility located International Departures Hall in Terminal 1  Hours: Daily 8:00 am - 10:00 pm.",
        doc_id="amenity_20",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Currency Exchange"},
    ),
    Document(
        text="Fast Food 714 is a restaurant located Near Gate A16 in Terminal 4 . Serving Mexican cuisine.  Hours: Daily 7:00 am - 11:00 pm.",
        doc_id="amenity_21",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Fast Food 714"},
    ),
    Document(
        text="Travel Essentials Store 265 is a shop located Near Gate A20 in Terminal 3 . Selling travel essentials.  Hours: Daily 9:00 am - 9:00 pm.",
        doc_id="amenity_22",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Travel Essentials Store 265"},
    ),
    Document(
        text="Sit-Down Restaurant 458 is a restaurant located Near Gate A13 in Terminal 3 . Serving American cuisine.  Hours: Daily 11:00 am - 9:00 pm.",
        doc_id="amenity_23",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Sit-Down Restaurant 458"},
    ),
    Document(
        text="Shop 692 is a shop located Near Gate B9 in Terminal 2 . Selling electronics.  Hours: Daily 9:00 am - 7:00 pm.",
        doc_id="amenity_24",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Shop 692"},
    ),
    Document(
        text="Restroom is a facility located Near Gate C3 in Terminal 1  Hours: 24/7.",
        doc_id="amenity_25",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Restroom"},
    ),
    Document(
        text="Coffee Shop 117 is a restaurant located Near Gate C10 in Terminal 2 . Serving Italian cuisine.  Hours: Daily 7:00 am - 10:00 pm.",
        doc_id="amenity_26",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Coffee Shop 117"},
    ),
    Document(
        text="Electronics Store 520 is a shop located Near Gate B3 in Terminal 3 . Selling electronics  Hours: Daily 8:00 am - 10:00 pm.",
        doc_id="amenity_27",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Electronics Store 520"},
    ),
    Document(
        text="Flight Deck Bar & Grill is a restaurant located Food Court Gate C3 in Terminal 1 . Casual restaurant with aviation-themed decor serving American classics and bar fare.  Hours: Daily 11:00 am-10:00 pm.",
        doc_id="amenity_28",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Flight Deck Bar & Grill"},
    ),
    Document(
        text="Starbucks Coffee is a restaurant located Pre-Security in All Terminals . International coffeehouse chain serving hot and cold beverages, pastries, and sandwiches.  Hours: Daily 5:00 am - 10:00 pm.",
        doc_id="amenity_29",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Starbucks Coffee"},
    ),
    Document(
        text="Starbucks Coffee is a restaurant located Near Gate C18 in Terminal 1 . International coffeehouse chain serving hot and cold beverages, pastries, and sandwiches.  Hours: Daily 5:00 am - 10:00 pm.",
        doc_id="amenity_30",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Starbucks Coffee"},
    ),
    Document(
        text="Travelmart is a shop located Gate B23 in Terminal 1 . Convenience store offering snacks, drinks, magazines, and travel essentials.  Hours: Daily 6:00 am-10:00 pm.",
        doc_id="amenity_31",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Travelmart"},
    ),
    Document(
        text="Airport Yoga Studio is a facility located Near Gate B19 in Terminal 3 . Studio offering yoga classes for all levels, including pre-flight stretches and relaxation.  Hours: Daily 7:00 am-8:00 pm.",
        doc_id="amenity_32",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Airport Yoga Studio"},
    ),
    Document(
        text="Pei Wei Asian Diner is a restaurant located Food Court Gate C3 in Terminal 2 . Fast-casual restaurant serving Asian-inspired dishes like noodle bowls and stir-frys.  Hours: Daily 11:00 am-10:00 pm.",
        doc_id="amenity_33",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Pei Wei Asian Diner"},
    ),
    Document(
        text="L'Occitane en Provence is a shop located Central Terminal in Terminal 2 . French beauty and fragrance company offering skincare, haircare, and fragrance products.  Hours: Daily 9:00 am-9:00 pm.",
        doc_id="amenity_34",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "L'Occitane en Provence"},
    ),
    Document(
        text="Airport Information Desk is a facility located Arrivals Hall in All Terminals . Information desk offering assistance with flight information, directions, and other airport services.  Hours: 24/7.",
        doc_id="amenity_35",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Airport Information Desk"},
    ),
    Document(
        text="Travelex ATM is a facility located Near Gate D4 in Terminal 3 . ATM offering access to multiple currencies at competitive rates.  Hours: 24/7.",
        doc_id="amenity_36",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Travelex ATM"},
    ),
    Document(
        text="Brookstone is a shop located Gate C35 in International Terminal A . Retailer offering a wide variety of gadgets, travel accessories, and novelty items.  Hours: Daily 10:00 am-8:00 pm.",
        doc_id="amenity_37",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Brookstone"},
    ),
    Document(
        text="Mother's Room is a facility located Level 2 Gate D8 in Terminal 1 . Private space for mothers to breastfeed or pump in a clean and comfortable environment.  Hours: 24/7.",
        doc_id="amenity_38",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Mother's Room"},
    ),
    Document(
        text="Gate Gourmet Deli is a restaurant located Gate D5 in Terminal 1 . Deli counter offering quick bites like sandwiches, salads, and wraps.  Hours: Daily 6:00 am-8:00 pm.",
        doc_id="amenity_39",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Gate Gourmet Deli"},
    ),
    Document(
        text="Dufry Duty Free is a shop located Gate E2 in International Terminal A . Duty-free shop offering a large selection of luxury goods, including perfumes, cosmetics, and liquor.  Hours: Daily 7:00 am-10:00 pm.",
        doc_id="amenity_40",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Dufry Duty Free"},
    ),
    Document(
        text="Power Charging Stations is a facility located Throughout airport in Throughout Terminals . Free power charging stations for laptops and mobile devices.  Hours: 24/7.",
        doc_id="amenity_41",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Power Charging Stations"},
    ),
    Document(
        text="Pret A Manger is a restaurant located Food Court Gate B18 in Terminal 3 . British-based sandwich and coffee chain serving fresh, made-to-order sandwiches and salads.  Hours: Daily 8:00 am-8:00 pm.",
        doc_id="amenity_42",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Pret A Manger"},
    ),
    Document(
        text="Victoria's Secret is a shop located Central Terminal in Terminal 2 . Lingerie and beauty retailer offering a selection of bras, panties, sleepwear, and fragrances.  Hours: Daily 10:00 am-9:00 pm.",
        doc_id="amenity_43",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Victoria's Secret"},
    ),
    Document(
        text="Baggage Storage is a facility located Arrivals Hall in Terminal 2 . Secure storage for luggage and personal belongings.  Hours: Daily 8:00 am-8:00 pm.",
        doc_id="amenity_44",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Baggage Storage"},
    ),
    Document(
        text="Travelex Currency Exchange is a facility located Gate C9 in International Terminal A . Currency exchange services for international travellers.  Hours: Daily 7:00 am-10:00 pm.",
        doc_id="amenity_45",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Travelex Currency Exchange"},
    ),
    Document(
        text="Cibo Express Gourmet Market is a shop located Gate C7 in International Terminal A . Gourmet market offering a selection of grab-and-go food options, including sandwiches, salads, and snacks.  Hours: Daily 6:00 am-10:00 pm.",
        doc_id="amenity_46",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Cibo Express Gourmet Market"},
    ),
    Document(
        text="Luggage Carts is a facility located Baggage Claim in All Terminals . Luggage carts available for rent to help with carrying belongings through the airport.  Hours: 24/7.",
        doc_id="amenity_47",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Luggage Carts"},
    ),
    Document(
        text="The Local Tap Room is a restaurant located Gate E11 in Terminal 1 . Craft beer bar offering a rotating selection of local and international beers on tap.  Hours: Daily 11:00 am-10:00 pm.",
        doc_id="amenity_48",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "The Local Tap Room"},
    ),
    Document(
        text="Book Passage is a shop located Central Terminal in Terminal 2 . Independent bookstore offering a diverse selection of books, magazines, and travel guides.  Hours: Daily 9:00 am-9:00 pm.",
        doc_id="amenity_49",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Book Passage"},
    ),
    Document(
        text="Chapel is a facility located Level 3 in Terminal 3 . Quiet space for prayer and reflection.  Hours: 24/7.",
        doc_id="amenity_50",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Chapel"},
    ),
    Document(
        text="Soup & Salad Station is a restaurant located Food Court Gate B18 in Terminal 1 . Counter offering a variety of soups, salads, and fresh bread.  Hours: Daily 10:00 am-8:00 pm.",
        doc_id="amenity_51",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Soup & Salad Station"},
    ),
    Document(
        text="The Hangar Bar & Grill is a restaurant located Food Court Gate B18 in Terminal 1 . Sports bar with memorabilia-themed decor serving American classics and watching live sports.\"  Hours: Daily 11:00 am-12:00 am.",
        doc_id="amenity_52",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "The Hangar Bar & Grill"},
    ),
    Document(
        text="Peet's Coffee & Tea is a restaurant located Pre-Security in Terminal 2 . Specialty coffee and tea retailer offering hot and cold beverages, pastries, and sandwiches.  Hours: Daily 5:00 am - 10:00 pm.",
        doc_id="amenity_53",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Peet's Coffee & Tea"},
    ),
    Document(
        text="Newsbeat is a shop located Gate B23 in Terminal 1 . Newsstand offering newspapers, magazines, and travel essentials.  Hours: Daily 6:00 am-10:00 pm.",
        doc_id="amenity_54",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Newsbeat"},
    ),
    Document(
        text="Xpress Spa is a facility located Level 3 in Terminal 3 . Walk-in spa offering massages, facials, and other treatments.  Hours: Daily 9:00 am-10:00 pm.",
        doc_id="amenity_55",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Xpress Spa"},
    ),
    Document(
        text="Panda Express is a restaurant located Food Court Gate A7 in Terminal 2 . Fast-casual restaurant serving Chinese-inspired dishes like orange chicken and chow mein.  Hours: Daily 11:00 am-10:00 pm.",
        doc_id="amenity_56",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Panda Express"},
    ),
    Document(
        text="Kiehl's is a shop located Central Terminal in Terminal 2 . Skincare and hair care retailer offering natural and high-quality products.  Hours: Daily 9:00 am-9:00 pm.",
        doc_id="amenity_57",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Kiehl's"},
    ),
    Document(
        text="Airport Help Center is a facility located Arrivals Hall in All Terminals . Help center offering assistance with lost and found, wheelchair services, and other airport assistance.  Hours: 24/7.",
        doc_id="amenity_58",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Airport Help Center"},
    ),
    Document(
        text="Bank of America ATM is a facility located Gate C13 in Terminal 3 . ATM offering access to cash with Bank of America accounts.  Hours: 24/7.",
        doc_id="amenity_59",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Bank of America ATM"},
    ),
    Document(
        text="Sunglass Hut is a shop located Gate C35 in International Terminal A . Retailer offering a selection of sunglasses from top brands.  Hours: Daily 10:00 am-8:00 pm.",
        doc_id="amenity_60",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Sunglass Hut"},
    ),
    Document(
        text="Family Restroom is a facility located Level 2 in Terminal 1 . Large restroom with changing table and space for families.  Hours: 24/7.",
        doc_id="amenity_61",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Family Restroom"},
    ),
    Document(
        text="Panera Bread is a restaurant located Gate D5 in Terminal 1 . Casual bakery-cafe serving sandwiches, salads, soups, and pastries.  Hours: Daily 6:00 am-8:00 pm.",
        doc_id="amenity_62",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Panera Bread"},
    ),
    Document(
        text="Gucci Duty Free is a shop located Gate E9 in International Terminal A . Luxury brand duty-free shop offering designer clothing, accessories, and fragrances.  Hours: Daily 7:00 am-10:00 pm.",
        doc_id="amenity_63",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Gucci Duty Free"},
    ),
    Document(
        text="Laptop Bar is a facility located Gate E4 in Terminal 2 . Bar and work space for travellers to work on laptops while enjoying coffee and snacks.  Hours: Daily 6:00 am-8:00 pm.",
        doc_id="amenity_64",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Laptop Bar"},
    ),
    Document(
        text="Subway is a restaurant located Food Court Gate B18 in Terminal 3 . Sandwich chain offering customizable subs and salads.  Hours: Daily 8:00 am-8:00 pm.",
        doc_id="amenity_65",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Subway"},
    ),
    Document(
        text="MAC Cosmetics is a shop located Central Terminal in Terminal 2 . Cosmetics retailer offering a wide variety of makeup products and consultations.  Hours: Daily 10:00 am-9:00 pm.",
        doc_id="amenity_66",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "MAC Cosmetics"},
    ),
    Document(
        text="Shoe Shine Service is a facility located Arrivals Hall in Terminal 2 . Professional shoe shine service to keep shoes looking their best.  Hours: Daily 8:00 am-8:00 pm.",
        doc_id="amenity_67",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Shoe Shine Service"},
    ),
    Document(
        text="Travel Plug Adapters Vending Machine is a facility located Gate E1 in International Terminal A . Vending machine offering travel plug adapters for international travellers.  Hours: 24/7.",
        doc_id="amenity_68",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Travel Plug Adapters Vending Machine"},
    ),
    Document(
        text="The Market is a shop located Gate C7 in International Terminal A . Convenience store offering a wide range of snacks, drinks, and travel essentials.  Hours: Daily 6:00 am-10:00 pm.",
        doc_id="amenity_69",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "The Market"},
    ),
    Document(
        text="Airport Shuttle is a facility located Baggage Claim in All Terminals . Shuttle service offering transportation to and from the airport and nearby hotels.  Hours: 24/7.",
        doc_id="amenity_70",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Airport Shuttle"},
    ),
    Document(
        text="The Wine Bar is a restaurant located Gate E11 in Terminal 1 . Bar offering a curated selection of wines by the glass and bottle.  Hours: Daily 11:00 am-10:00 pm.",
        doc_id="amenity_71",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "The Wine Bar"},
    ),
    Document(
        text="The Reader's Choice is a shop located Central Terminal in Terminal 2 . Bookstore offering a full selection of books, magazines, and newspapers.  Hours: Daily 9:00 am-9:00 pm.",
        doc_id="amenity_72",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "The Reader's Choice"},
    ),
    Document(
        text="Meditation Room is a facility located Level 3 in Terminal 3 . Quiet space for individual meditation and relaxation.  Hours: 24/7.",
        doc_id="amenity_73",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Meditation Room"},
    ),
    Document(
        text="The Deli Counter is a restaurant located Food Court Gate A7 in Terminal 1 . Deli counter offering freshly prepared sandwiches and wraps.  Hours: Daily 8:00 am-11:00 pm.",
        doc_id="amenity_74",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "The Deli Counter"},
    ),
    Document(
        text="La Crêperie is a restaurant located Food Court Gate A7 in Terminal 1 . Charming eatery serving sweet and savory crêpes with a variety of fillings.  Hours: Daily 7:00 am-10:00 pm.",
        doc_id="amenity_75",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "La Crêperie"},
    ),
    Document(
        text="Teavana is a shop located Gate B17 in Terminal 1 . Specialty tea shop offering loose leaf teas, tea blends, and tea accessories.  Hours: Daily 6:00 am - 10:00 pm.",
        doc_id="amenity_76",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Teavana"},
    ),
    Document(
        text="Currency Exchange Kiosk is a facility located Gate E38 in International Terminal A . Automated currency exchange kiosk offering competitive rates.  Hours: 24/7.",
        doc_id="amenity_77",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Currency Exchange Kiosk"},
    ),
    Document(
        text="Yoga and Meditation Studio is a facility located Level 2 in Terminal 3 . Studio offering yoga classes and meditation sessions to help travelers unwind.  Hours: Daily 7:00 am - 8:00 pm.",
        doc_id="amenity_78",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Yoga and Meditation Studio"},
    ),
    Document(
        text="Thai Express is a restaurant located Food Court Gate A7 in Terminal 2 . Fast-casual restaurant serving authentic Thai dishes like pad thai and green curry.  Hours: Daily 11:00 am-10:00 pm.",
        doc_id="amenity_79",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Thai Express"},
    ),
    Document(
        text="Crabtree & Evelyn is a shop located Central Terminal in Terminal 2 . British lifestyle brand offering natural toiletries, fragrances, and gifts.  Hours: Daily 9:00 am-9:00 pm.",
        doc_id="amenity_80",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Crabtree & Evelyn"},
    ),
    Document(
        text="Airport Information Kiosk is a facility located Arrivals Hall in All Terminals . Interactive touch-screen kiosk providing flight information, airport maps, and other helpful resources.  Hours: 24/7.",
        doc_id="amenity_81",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Airport Information Kiosk"},
    ),
    Document(
        text="Shoe Valet is a facility located Gate E8 in Terminal 2 . Service that allows travelers to drop off and pick up their shoes for polishing while they explore the airport.  Hours: Daily 8:00 am-8:00 pm.",
        doc_id="amenity_82",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Shoe Valet"},
    ),
    Document(
        text="Tech Gear is a shop located Gate C32 in International Terminal A . Retailer specializing in travel tech accessories like headphones, chargers, and portable power banks.  Hours: Daily 10:00 am-8:00 pm.",
        doc_id="amenity_83",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Tech Gear"},
    ),
    Document(
        text="Mobile Device Charging Station is a facility located Gate B18 in Terminal 1 . Secure lockers where travelers can charge their mobile devices while exploring the airport.  Hours: 24/7.",
        doc_id="amenity_84",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Mobile Device Charging Station"},
    ),
    Document(
        text="Homebaked is a restaurant located Gate D12 in Terminal 1 . Bakery offering fresh pastries, cakes, and breads.  Hours: Daily 6:00 am-8:00 pm.",
        doc_id="amenity_85",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Homebaked"},
    ),
    Document(
        text="Hermes Duty Free is a shop located Gate E18 in International Terminal A . High-end French brand duty-free shop offering luxury goods and accessories.  Hours: Daily 7:00 am-10:00 pm.",
        doc_id="amenity_86",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Hermes Duty Free"},
    ),
    Document(
        text="Sleep Pods is a facility located Gate E4 in Terminal 2 . Private pods with reclining chairs and soundproofing for short naps or rest.  Hours: 24/7.",
        doc_id="amenity_87",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Sleep Pods"},
    ),
    Document(
        text="Freshii is a restaurant located Gate C18 in Terminal 3 . Healthy fast-casual restaurant with custom salads, wraps, and bowls.  Hours: Daily 8:00 am-8:00 pm.",
        doc_id="amenity_88",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Freshii"},
    ),
    Document(
        text="Kikki.K is a shop located Central Terminal in Terminal 2 . Stationery and gift shop offering a curated selection of notebooks, pens, and travel accessories.  Hours: Daily 10:00 am-9:00 pm.",
        doc_id="amenity_89",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Kikki.K"},
    ),
    Document(
        text="Dry Cleaning & Laundry Service is a facility located Arrivals Hall in Terminal 2 . Service offering dry cleaning and laundry services for travelers' clothes.  Hours: Daily 8:00 am-8:00 pm.",
        doc_id="amenity_90",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Dry Cleaning & Laundry Service"},
    ),
    Document(
        text="Public Showers is a facility located Gate E29 in International Terminal A . Shower facilities with towels and toiletries where travelers can freshen up.  Hours: Daily 7:00 am-10:00 pm.",
        doc_id="amenity_91",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Public Showers"},
    ),
    Document(
        text="Travel Essentials is a shop located Gate C7 in International Terminal A . Convenience store offering necessities like travel size toiletries, medications, and headphones.  Hours: Daily 6:00 am-10:00 pm.",
        doc_id="amenity_92",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Travel Essentials"},
    ),
    Document(
        text="Airport Limousine Service is a facility located Baggage Claim in All Terminals . Luxury limousine service for transportation to and from the airport.  Hours: 24/7.",
        doc_id="amenity_93",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Airport Limousine Service"},
    ),
    Document(
        text="The Wine Cellar is a restaurant located Gate E11 in Terminal 1 . High-end wine bar offering a vast selection of rare and vintage wines by the glass and bottle.  Hours: Daily 11:00 am-10:00 pm.",
        doc_id="amenity_94",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "The Wine Cellar"},
    ),
    Document(
        text="Bookworm Books is a shop located Central Terminal in Terminal 2 . Independent bookstore specializing in fiction, travel guides, and children's books.  Hours: Daily 9:00 am-9:00 pm.",
        doc_id="amenity_95",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Bookworm Books"},
    ),
    Document(
        text="Yoga Studio Store is a facility located Level 3 in Terminal 3 . Shop selling yoga apparel, equipment, and accessories.  Hours: Sunday-Thursday 11:00 am-8:00 pm.",
        doc_id="amenity_96",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Yoga Studio Store"},
    ),
    Document(
        text="Travelex is a facility located Multiple locations throughout terminals in All Terminals . Global currency exchange services  Hours: Sunday-Thursday 11:00 am-8:00 pm.",
        doc_id="amenity_97",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Travelex"},
    ),
    Document(
        text="Minute Suites is a facility located Near Gate D12 in Terminal 3 . Compact hotel rooms for short stays or naps  Hours: 24/7.",
        doc_id="amenity_98",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Minute Suites"},
    ),
    Document(
        text="Yoga & Meditation Room is a facility located Across from Gate C8 in Terminal 2 . A quiet space for stretching, relaxation, and meditation  Hours: Daily 6:00 am - 10:00 pm.",
        doc_id="amenity_99",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Yoga & Meditation Room"},
    ),
    Document(
        text="The Spot is a restaurant located Near International Departures in All Terminals . Upscale bar with craft cocktails and gourmet bites  Hours: Daily 11:00 am - 11:00 pm.",
        doc_id="amenity_100",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "The Spot"},
    ),
    Document(
        text="Baggage Storage is a facility located Near baggage claim in All Terminals . Secure luggage storage for short-term and long-term needs  Hours: Monday-Saturday 8:00 am-11:00 pm.",
        doc_id="amenity_101",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Baggage Storage"},
    ),
    Document(
        text="The Executive Lounge is a facility located Across from Gate A15 in International Terminal A . Premium lounge with Wi-Fi, snacks, showers, and comfortable seating  Hours: Daily 8:00 am-11:00 pm.",
        doc_id="amenity_102",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "The Executive Lounge"},
    ),
    Document(
        text="Pet Relief Area is a facility located Near Gate B7 and outside near Ground Transportation in Terminal 1 & Outdoors . Designated indoor or outdoor space for traveling pets  Hours: 24/7.",
        doc_id="amenity_103",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Pet Relief Area"},
    ),
    Document(
        text="Interfaith Chapel is a facility located Across from Gate D7 in Terminal 3 . Quiet space for prayer, reflection, and meditation  Hours: Sunday-Friday 6:00 am - 9:00 pm.",
        doc_id="amenity_104",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Interfaith Chapel"},
    ),
    Document(
        text="Johnnie Walker Lounge is a restaurant located Near Gate C2 in Terminal 2 . Whiskey-focused lounge with tastings and food  Hours: Daily 11:00 am - 9:00 pm.",
        doc_id="amenity_105",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Johnnie Walker Lounge"},
    ),
    Document(
        text="Children's Book Nook is a facility located Across from Gate D1 in Terminal 3 . Reading area with children's books and comfy seating  Hours: Sunday-Friday 8:00 am - 8:00 pm.",
        doc_id="amenity_106",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Children's Book Nook"},
    ),
    Document(
        text="Airport Pharmacy is a facility located Near Baggage Claim in All Terminals . Prescription medications and over-the-counter essentials  Hours: Daily 9:00 am - 7:00 pm.",
        doc_id="amenity_107",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Airport Pharmacy"},
    ),
    Document(
        text="Sunglass Station is a shop located Across from Gate A11 in International Terminal A . Large selection of sunglasses and travel accessories  Hours: Sunday-Friday 8:00 am - 9:00 pm.",
        doc_id="amenity_108",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Sunglass Station"},
    ),
    Document(
        text="The Wine Bar is a restaurant located Near Gate B9 in Terminal 1 . Featuring wines by the glass, tasting flights, and small plates  Hours: Daily 11:00 am - 10:00 pm.",
        doc_id="amenity_109",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "The Wine Bar"},
    ),
    Document(
        text="Luggage Repair Shop is a facility located Near Gate B18 in Terminal 1 . On-site repair for damaged luggage and travel gear  Hours: Daily 9:00 am - 5:00 pm.",
        doc_id="amenity_110",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Luggage Repair Shop"},
    ),
    Document(
        text="Shoe Shine Service is a facility located Main Concourse in All Terminals . Professional shoe cleaning and polishing service  Hours: Daily 7:00 am - 7:00 pm.",
        doc_id="amenity_111",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Shoe Shine Service"},
    ),
    Document(
        text="Tech Repair Kiosk is a shop located Near Gate A8 in International Terminal A . Phone repair, accessory sales, and tech troubleshooting  Hours: Daily 10:00 am - 8:00 pm.",
        doc_id="amenity_112",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Tech Repair Kiosk"},
    ),
    Document(
        text="Local Coffee Roaster is a restaurant located Near Gate D6 in Terminal 3 . Featuring specialty coffee from local roasters  Hours: Daily 7:00 am - 8:00 pm.",
        doc_id="amenity_113",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Local Coffee Roaster"},
    ),
    Document(
        text="Art Gallery is a facility located Main Concourse in All Terminals . Rotating exhibitions of regional and international artists  Hours: Daily 10:00 am - 6:00 pm.",
        doc_id="amenity_114",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Art Gallery"},
    ),
    Document(
        text="Duty-Free Spirits is a shop located International Departures Hall in All Terminals . Spirits, wines, and liquors at duty-free prices  Hours: Daily 9:00 am - 9:00 pm.",
        doc_id="amenity_115",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Duty-Free Spirits"},
    ),
    Document(
        text="Sushi & Sake Bar is a restaurant located Near Gate C16 in Terminal 2 . Fresh sushi, rolls, and an extensive sake selection  Hours: Daily 11:00 am - 10:00 pm.",
        doc_id="amenity_116",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Sushi & Sake Bar"},
    ),
    Document(
        text="Play Port Arcade is a facility located Near Gate B4 in Terminal 1 . Classic and modern arcade games for all ages  Hours: Sunday-Friday 9:00 am - 8:00 pm.",
        doc_id="amenity_117",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Play Port Arcade"},
    ),
    Document(
        text="Mobile Charging Lockers is a facility located Multiple locations in All Terminals . Secure lockers to charge phones and devices  Hours: 24/7.",
        doc_id="amenity_118",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Mobile Charging Lockers"},
    ),
    Document(
        text="Fresh Market is a restaurant located Near Gate A5 in International Terminal A . Grab-and-go salads, sandwiches, and healthy snacks  Hours: Sunday-Friday 8:00 am - 7:00 pm.",
        doc_id="amenity_119",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Fresh Market"},
    ),
    Document(
        text="Pop-up Retail is a shop located Near Gate D9 in Terminal 3 . Rotating boutiques featuring local artisans and brands  Hours: Monday-Saturday 8:00 am-11:00 pm.",
        doc_id="amenity_120",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Pop-up Retail"},
    ),
    Document(
        text="Airport Nursery is a facility located Near Gate C11 in Terminal 2 . Private area for breastfeeding and infant care  Hours: 24/7.",
        doc_id="amenity_121",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Airport Nursery"},
    ),
    Document(
        text="Golf Simulator is a facility located Near Gate A19 in International Terminal A . Virtual golf experience for practice and fun  Hours: Sunday-Thursday 10:00 am - 8:00 pm.",
        doc_id="amenity_122",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Golf Simulator"},
    ),
    Document(
        text="Hair Salon is a facility located Main Concourse in All Terminals . Haircuts, styling, and beauty treatments  Hours: Daily 9:00 am - 7:00 pm.",
        doc_id="amenity_123",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Hair Salon"},
    ),
    Document(
        text="News & Gifts is a shop located Gate B18 in All Terminals . Magazines, newspapers, snacks, and souvenirs  Hours: Daily 8:00 am-11:00 pm.",
        doc_id="amenity_124",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "News & Gifts"},
    ),
    Document(
        text="News & Gifts is a shop located Gate E20 in All Terminals . Magazines, newspapers, snacks, and souvenirs  Hours: Daily 8:00 am-11:00 pm.",
        doc_id="amenity_125",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "News & Gifts"},
    ),
    Document(
        text="Tax Refund Service is a facility located International Departures Hall in Terminal 1 . Claim tax refunds on eligible purchases  Hours: Daily 8:00 am-11:00 pm.",
        doc_id="amenity_126",
        metadata={"topic": "amenity", "source": "amenity_dataset", "name": "Tax Refund Service"},
    ),
    Document(
        text="# Cymbal Air: Passenger Policy  \n## Ticket Purchase and Changes\nTypes of Fares: Cymbal Air offers a variety of fares (Economy, Premium Economy, Business Class, and First Class). Fare restrictions, such as change fees and refundability, vary depending on the fare purchased.",
        doc_id="policy_0",
        metadata={"topic": "policy", "source": "cymbalair_policy"},
    ),
    Document(
        text="Changes: Changes to tickets are permitted at any time until 60 minutes prior to scheduled departure. There are no fees for changes as long as the new ticket is on Cymbal Air and is at an equal or lower price.  If the new ticket has a higher price, the customer must pay the difference between the new and old fares.  Changes to a non-Cymbal-Air flight include a $100 change fee.",
        doc_id="policy_1",
        metadata={"topic": "policy", "source": "cymbalair_policy"},
    ),
    Document(
        text="Cancellations: Fully refundable tickets can be canceled at any time until 60 minutes prior to scheduled departure for a full refund.  For non-refundable tickets, there will be no cost associated with cancellation within 24 hours of ticket purchase. After 24 hours of ticket purchase, there will be a $200 fee for ticket cancellation. Cancellations less than 24 hours before scheduled departure receive no refund.",
        doc_id="policy_2",
        metadata={"topic": "policy", "source": "cymbalair_policy"},
    ),
    Document(
        text="Payment of refunds: refunds for fully refundable tickets will be returned to the original method of payment within 3-5 business days.  Refunds for non-refundable tickets, less fees, will be refunded in the form of a trip credit which can be applied to future Cymbal Air flights.",
        doc_id="policy_3",
        metadata={"topic": "policy", "source": "cymbalair_policy"},
    ),
    Document(
        text="## Baggage\nChecked Baggage: Economy passengers are allowed 2 checked bags. Business class and First class passengers are allowed 4 checked bags. Additional baggage will cost $70 and a $30 fee applies for all checked bags over 50 lbs. Cymbal Air cannot accept checked bags over 100 lbs. We only accept checked bags up to 115 inches in total dimensions (length + width + height), and oversized baggage will cost $30. Checked bags above 160 inches in total dimensions will not be accepted.",
        doc_id="policy_4",
        metadata={"topic": "policy", "source": "cymbalair_policy"},
    ),
    Document(
        text="Carry-on Baggage: Passengers are allowed one carry-on bag and one personal item. These items must meet size and weight restrictions.\nLiability: Cymbal Air assumes limited liability for lost, damaged, or delayed baggage. Passengers are encouraged to purchase travel insurance for additional protection.",
        doc_id="policy_5",
        metadata={"topic": "policy", "source": "cymbalair_policy"},
    ),
    Document(
        text="## Check-in and Boarding\nCheck-in: Passengers are advised to check in online or at the airport kiosk within the specified timeframes before departure. Check-in deadlines are 1 hour prior to departure time.\nBoarding: Boarding will begin approximately 30 minutes prior to departure. Passengers must present a valid boarding pass and government-issued ID.\nGate Closure: Boarding gates close 10 minutes prior to departure. Late passengers may not be permitted to board.",
        doc_id="policy_6",
        metadata={"topic": "policy", "source": "cymbalair_policy"},
    ),
    Document(
        text="## Special Assistance\nPassengers with Disabilities: Cymbal Air is committed to providing accommodations for passengers with disabilities. Please contact us at least 48 hours before departure to arrange assistance.\nUnaccompanied Minors: We offer an unaccompanied minor program for children traveling alone. Fees apply. Contact us for details.",
        doc_id="policy_7",
        metadata={"topic": "policy", "source": "cymbalair_policy"},
    ),
    Document(
        text="Traveling with Pets: Pets may be allowed in the cabin or as checked baggage depending on size and breed. Fees and restrictions apply. Please consult our website.",
        doc_id="policy_8",
        metadata={"topic": "policy", "source": "cymbalair_policy"},
    ),
    Document(
        text="##  Overbooking\nIn the rare event of an overbooked flight, Cymbal Air will first seek volunteers to give up their seats in exchange for compensation. If insufficient volunteers are found, passengers may be denied boarding involuntarily in accordance with our overbooking policy.",
        doc_id="policy_9",
        metadata={"topic": "policy", "source": "cymbalair_policy"},
    ),
    Document(
        text="## Flight Delays and Cancellations\nCymbal Air strives to maintain on-time performance, but disruptions due to weather, mechanical issues, or other events may occur. In the event of delays or cancellations:\nRebooking: We will make reasonable efforts to rebook affected passengers on the next available flight.\nCompensation: Compensation may be provided in certain situations as outlined by our policies and regulations.",
        doc_id="policy_10",
        metadata={"topic": "policy", "source": "cymbalair_policy"},
    ),
    Document(
        text="United Airlines flight UA 1532 departs from San Francisco International Airport (SFO) at gate E49 on 2025-01-01 at 05:50, arriving at Denver International Airport (DEN) at gate D6 at 09:23.",
        doc_id="flight_0",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 1532"},
    ),
    Document(
        text="United Airlines flight UA 1440 departs from San Francisco International Airport (SFO) at gate E48 on 2025-01-08 at 06:21, arriving at San Diego International Airport (SAN) at gate A42 at 07:52.",
        doc_id="flight_1",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 1440"},
    ),
    Document(
        text="SkyWest Airlines flight OO 5426 departs from San Francisco International Airport (SFO) at gate D5 on 2025-01-15 at 19:01, arriving at San Luis County Regional Airport (SBP) at gate E24 at 20:01.",
        doc_id="flight_2",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "SkyWest Airlines", "flight_number": "OO 5426"},
    ),
    Document(
        text="United Airlines flight UA 1079 departs from San Francisco International Airport (SFO) at gate E15 on 2025-01-23 at 11:32, arriving at General Edward Lawrence Logan International Airport (BOS) at gate B10 at 20:03.",
        doc_id="flight_3",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 1079"},
    ),
    Document(
        text="United Airlines flight UA 1571 departs from San Francisco International Airport (SFO) at gate D45 on 2025-01-30 at 16:20, arriving at General Edward Lawrence Logan International Airport (BOS) at gate A25 at 00:43.",
        doc_id="flight_4",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 1571"},
    ),
    Document(
        text="American Airlines flight AA 164 departs from San Francisco International Airport (SFO) at gate D9 on 2025-02-08 at 08:41, arriving at John F Kennedy International Airport (JFK) at gate A20 at 16:34.",
        doc_id="flight_5",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "American Airlines", "flight_number": "AA 164"},
    ),
    Document(
        text="American Airlines flight AA 1611 departs from Dallas Fort Worth International Airport (DFW) at gate D33 on 2025-02-15 at 21:33, arriving at San Francisco International Airport (SFO) at gate D20 at 23:07.",
        doc_id="flight_6",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "American Airlines", "flight_number": "AA 1611"},
    ),
    Document(
        text="United Airlines flight UA 1744 departs from Seattle Tacoma International Airport (SEA) at gate B24 on 2025-02-23 at 09:24, arriving at San Francisco International Airport (SFO) at gate C47 at 11:29.",
        doc_id="flight_7",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 1744"},
    ),
    Document(
        text="SkyWest Airlines flight OO 5426 departs from Redding Municipal Airport (RDD) at gate A38 on 2025-03-02 at 14:48, arriving at San Francisco International Airport (SFO) at gate B33 at 15:55.",
        doc_id="flight_8",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "SkyWest Airlines", "flight_number": "OO 5426"},
    ),
    Document(
        text="Alaska Airlines flight AS 223 departs from San Francisco International Airport (SFO) at gate D27 on 2025-03-09 at 20:30, arriving at Portland International Airport (PDX) at gate A11 at 22:07.",
        doc_id="flight_9",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Alaska Airlines", "flight_number": "AS 223"},
    ),
    Document(
        text="SkyWest Airlines flight OO 5625 departs from San Francisco International Airport (SFO) at gate E22 on 2025-03-16 at 22:16, arriving at Meadows Field (BFL) at gate B29 at 23:22.",
        doc_id="flight_10",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "SkyWest Airlines", "flight_number": "OO 5625"},
    ),
    Document(
        text="United Airlines flight UA 1564 departs from San Francisco International Airport (SFO) at gate C5 on 2025-03-24 at 10:52, arriving at Chicago O'Hare International Airport (ORD) at gate B9 at 16:53.",
        doc_id="flight_11",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 1564"},
    ),
    Document(
        text="United Airlines flight UA 1668 departs from San Francisco International Airport (SFO) at gate C2 on 2025-03-31 at 12:07, arriving at Newark Liberty International Airport (EWR) at gate A15 at 21:24.",
        doc_id="flight_12",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 1668"},
    ),
    Document(
        text="Cymbal Air flight CY 932 departs from San Francisco International Airport (SFO) at gate D39 on 2025-04-07 at 15:39, arriving at Los Angeles International Airport (LAX) at gate E46 at 16:58.",
        doc_id="flight_13",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Cymbal Air", "flight_number": "CY 932"},
    ),
    Document(
        text="United Airlines flight UA 1190 departs from Washington Dulles International Airport (IAD) at gate C38 on 2025-04-14 at 14:12, arriving at San Francisco International Airport (SFO) at gate B34 at 16:54.",
        doc_id="flight_14",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 1190"},
    ),
    Document(
        text="American Airlines flight AA 1611 departs from Chicago O'Hare International Airport (ORD) at gate E14 on 2025-04-21 at 16:55, arriving at San Francisco International Airport (SFO) at gate E47 at 19:44.",
        doc_id="flight_15",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "American Airlines", "flight_number": "AA 1611"},
    ),
    Document(
        text="SkyWest Airlines flight OO 6252 departs from Mahlon Sweet Field (EUG) at gate A35 on 2025-04-28 at 19:50, arriving at San Francisco International Airport (SFO) at gate B21 at 22:06.",
        doc_id="flight_16",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "SkyWest Airlines", "flight_number": "OO 6252"},
    ),
    Document(
        text="United Airlines flight UA 1199 departs from Newark Liberty International Airport (EWR) at gate D22 on 2025-05-06 at 08:32, arriving at San Francisco International Airport (SFO) at gate B28 at 11:50.",
        doc_id="flight_17",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 1199"},
    ),
    Document(
        text="United Airlines flight UA 292 departs from Dallas Fort Worth International Airport (DFW) at gate A9 on 2025-05-13 at 09:34, arriving at San Francisco International Airport (SFO) at gate A14 at 11:17.",
        doc_id="flight_18",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 292"},
    ),
    Document(
        text="United Airlines flight UA 486 departs from McCarran International Airport (LAS) at gate C26 on 2025-05-20 at 13:00, arriving at San Francisco International Airport (SFO) at gate C16 at 14:47.",
        doc_id="flight_19",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 486"},
    ),
    Document(
        text="United Airlines flight UA 1185 departs from San Francisco International Airport (SFO) at gate C49 on 2025-05-27 at 17:21, arriving at Newark Liberty International Airport (EWR) at gate B46 at 01:44.",
        doc_id="flight_20",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 1185"},
    ),
    Document(
        text="Southwest Airlines flight WN 2853 departs from Phoenix Sky Harbor International Airport (PHX) at gate E34 on 2025-06-03 at 12:10, arriving at San Francisco International Airport (SFO) at gate D18 at 14:00.",
        doc_id="flight_21",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Southwest Airlines", "flight_number": "WN 2853"},
    ),
    Document(
        text="Alaska Airlines flight AS 318 departs from Seattle Tacoma International Airport (SEA) at gate A9 on 2025-06-10 at 09:40, arriving at San Francisco International Airport (SFO) at gate A18 at 11:44.",
        doc_id="flight_22",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Alaska Airlines", "flight_number": "AS 318"},
    ),
    Document(
        text="United Airlines flight UA 455 departs from San Francisco International Airport (SFO) at gate E9 on 2025-06-16 at 22:56, arriving at General Edward Lawrence Logan International Airport (BOS) at gate E4 at 07:22.",
        doc_id="flight_23",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 455"},
    ),
    Document(
        text="Cymbal Air flight CY 923 departs from Los Angeles International Airport (LAX) at gate A3 on 2025-06-23 at 16:35, arriving at San Francisco International Airport (SFO) at gate E50 at 17:45.",
        doc_id="flight_24",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Cymbal Air", "flight_number": "CY 923"},
    ),
    Document(
        text="US Airways flight US 574 departs from San Francisco International Airport (SFO) at gate E41 on 2025-06-30 at 11:50, arriving at Phoenix Sky Harbor International Airport (PHX) at gate B3 at 13:50.",
        doc_id="flight_25",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "US Airways", "flight_number": "US 574"},
    ),
    Document(
        text="United Airlines flight UA 222 departs from Chicago O'Hare International Airport (ORD) at gate E40 on 2025-07-07 at 14:32, arriving at San Francisco International Airport (SFO) at gate D23 at 17:01.",
        doc_id="flight_26",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 222"},
    ),
    Document(
        text="SkyWest Airlines flight OO 6260 departs from San Francisco International Airport (SFO) at gate C29 on 2025-07-14 at 09:01, arriving at San Diego International Airport (SAN) at gate E13 at 10:41.",
        doc_id="flight_27",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "SkyWest Airlines", "flight_number": "OO 6260"},
    ),
    Document(
        text="SkyWest Airlines flight OO 4976 departs from Santa Barbara Municipal Airport (SBA) at gate C36 on 2025-07-20 at 13:41, arriving at San Francisco International Airport (SFO) at gate A16 at 14:41.",
        doc_id="flight_28",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "SkyWest Airlines", "flight_number": "OO 4976"},
    ),
    Document(
        text="American Airlines flight AA 1454 departs from San Francisco International Airport (SFO) at gate B6 on 2025-07-27 at 05:18, arriving at Dallas Fort Worth International Airport (DFW) at gate E10 at 10:30.",
        doc_id="flight_29",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "American Airlines", "flight_number": "AA 1454"},
    ),
    Document(
        text="SkyWest Airlines flight OO 6380 departs from Santa Barbara Municipal Airport (SBA) at gate B30 on 2025-08-02 at 08:58, arriving at San Francisco International Airport (SFO) at gate C47 at 10:07.",
        doc_id="flight_30",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "SkyWest Airlines", "flight_number": "OO 6380"},
    ),
    Document(
        text="Southwest Airlines flight WN 4341 departs from San Francisco International Airport (SFO) at gate B20 on 2025-08-08 at 11:16, arriving at San Diego International Airport (SAN) at gate E34 at 12:34.",
        doc_id="flight_31",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Southwest Airlines", "flight_number": "WN 4341"},
    ),
    Document(
        text="SkyWest Airlines flight OO 4573 departs from San Francisco International Airport (SFO) at gate A5 on 2025-08-14 at 17:46, arriving at Salt Lake City International Airport (SLC) at gate D6 at 20:38.",
        doc_id="flight_32",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "SkyWest Airlines", "flight_number": "OO 4573"},
    ),
    Document(
        text="JetBlue Airways flight B6 833 departs from General Edward Lawrence Logan International Airport (BOS) at gate B41 on 2025-08-20 at 20:39, arriving at San Francisco International Airport (SFO) at gate C44 at 00:06.",
        doc_id="flight_33",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "JetBlue Airways", "flight_number": "B6 833"},
    ),
    Document(
        text="Hawaiian Airlines flight HA 42 departs from Kahului Airport (OGG) at gate B20 on 2025-08-27 at 14:36, arriving at San Francisco International Airport (SFO) at gate A32 at 22:20.",
        doc_id="flight_34",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Hawaiian Airlines", "flight_number": "HA 42"},
    ),
    Document(
        text="Delta Air Lines flight DL 1680 departs from Hartsfield Jackson Atlanta International Airport (ATL) at gate D1 on 2025-09-03 at 11:12, arriving at San Francisco International Airport (SFO) at gate D33 at 12:57.",
        doc_id="flight_35",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Delta Air Lines", "flight_number": "DL 1680"},
    ),
    Document(
        text="United Airlines flight UA 1134 departs from Chicago O'Hare International Airport (ORD) at gate D40 on 2025-09-10 at 20:17, arriving at San Francisco International Airport (SFO) at gate E41 at 22:46.",
        doc_id="flight_36",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 1134"},
    ),
    Document(
        text="SkyWest Airlines flight OO 6326 departs from San Francisco International Airport (SFO) at gate D48 on 2025-09-17 at 18:43, arriving at Santa Barbara Municipal Airport (SBA) at gate D32 at 19:47.",
        doc_id="flight_37",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "SkyWest Airlines", "flight_number": "OO 6326"},
    ),
    Document(
        text="Delta Air Lines flight DL 430 departs from John F Kennedy International Airport (JFK) at gate A9 on 2025-09-24 at 14:15, arriving at San Francisco International Airport (SFO) at gate B35 at 17:32.",
        doc_id="flight_38",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Delta Air Lines", "flight_number": "DL 430"},
    ),
    Document(
        text="Southwest Airlines flight WN 1600 departs from San Angelo Regional Mathis Field (SJT) at gate D36 on 2025-10-01 at 12:21, arriving at San Francisco International Airport (SFO) at gate C39 at 13:53.",
        doc_id="flight_39",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Southwest Airlines", "flight_number": "WN 1600"},
    ),
    Document(
        text="Delta Air Lines flight DL 198 departs from San Francisco International Airport (SFO) at gate A31 on 2025-10-14 at 14:18, arriving at Easterwood Field (CLL) at gate D44 at 16:54.",
        doc_id="flight_40",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Delta Air Lines", "flight_number": "DL 198"},
    ),
    Document(
        text="Southwest Airlines flight WN 2887 departs from Billings Logan International Airport (BIL) at gate E32 on 2025-10-27 at 15:21, arriving at San Francisco International Airport (SFO) at gate B18 at 18:53.",
        doc_id="flight_41",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Southwest Airlines", "flight_number": "WN 2887"},
    ),
    Document(
        text="United Airlines flight UA 516 departs from San Francisco International Airport (SFO) at gate B19 on 2025-11-05 at 09:18, arriving at Washington Dulles International Airport (IAD) at gate D25 at 17:12.",
        doc_id="flight_42",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 516"},
    ),
    Document(
        text="Southwest Airlines flight WN 2416 departs from San Francisco International Airport (SFO) at gate D50 on 2025-11-12 at 05:24, arriving at McCarran International Airport (LAS) at gate D18 at 06:44.",
        doc_id="flight_43",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Southwest Airlines", "flight_number": "WN 2416"},
    ),
    Document(
        text="Delta Air Lines flight DL 1455 departs from Cincinnati Northern Kentucky International Airport (CVG) at gate B27 on 2025-11-18 at 16:24, arriving at San Francisco International Airport (SFO) at gate E46 at 18:12.",
        doc_id="flight_44",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Delta Air Lines", "flight_number": "DL 1455"},
    ),
    Document(
        text="Southwest Airlines flight WN 707 departs from John Wayne Airport-Orange County Airport (SNA) at gate D8 on 2025-11-25 at 15:59, arriving at San Francisco International Airport (SFO) at gate E11 at 17:21.",
        doc_id="flight_45",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Southwest Airlines", "flight_number": "WN 707"},
    ),
    Document(
        text="Alaska Airlines flight AS 315 departs from San Francisco International Airport (SFO) at gate D6 on 2025-12-02 at 16:31, arriving at Seattle Tacoma International Airport (SEA) at gate E7 at 18:33.",
        doc_id="flight_46",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Alaska Airlines", "flight_number": "AS 315"},
    ),
    Document(
        text="Alaska Airlines flight AS 309 departs from San Francisco International Airport (SFO) at gate A10 on 2025-12-09 at 20:22, arriving at Seattle Tacoma International Airport (SEA) at gate E9 at 22:21.",
        doc_id="flight_47",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Alaska Airlines", "flight_number": "AS 309"},
    ),
    Document(
        text="Delta Air Lines flight DL 2763 departs from San Francisco International Airport (SFO) at gate A14 on 2025-12-17 at 11:59, arriving at Los Angeles International Airport (LAX) at gate D33 at 13:25.",
        doc_id="flight_48",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "Delta Air Lines", "flight_number": "DL 2763"},
    ),
    Document(
        text="United Airlines flight UA 468 departs from Seattle Tacoma International Airport (SEA) at gate E11 on 2025-12-24 at 07:26, arriving at San Francisco International Airport (SFO) at gate C30 at 09:23.",
        doc_id="flight_49",
        metadata={"topic": "flight", "source": "flights_dataset", "airline": "United Airlines", "flight_number": "UA 468"},
    ),
]
