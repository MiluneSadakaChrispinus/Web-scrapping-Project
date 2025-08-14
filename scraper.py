import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# Reusable headers for all requests
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

# --- BBC ---
def scrape_bbc():
    url = "https://www.bbc.com/news"
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.content, 'html.parser')
    articles = []

    for item in soup.select("a[href*='/news/']"):
        title = item.get_text(strip=True)
        link = item.get("href")
        if title and link:
            full_link = urljoin(url, link)
            articles.append({"title": title, "link": full_link, "source": "BBC"})

    print(f"BBC: {len(articles)} articles")
    return articles[:10]

# --- Al Jazeera ---
def scrape_aljazeera():
    url = "https://www.aljazeera.com/news"
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.content, 'html.parser')
    articles = []

    for item in soup.select("a.u-clickable-card__link"):
        title = item.get_text(strip=True)
        link = item.get("href")
        if title and link:
            full_link = urljoin(url, link)
            articles.append({"title": title, "link": full_link, "source": "Al Jazeera"})

    print(f"Al Jazeera: {len(articles)} articles")
    return articles[:10]

# --- CNN ---
def scrape_cnn():
    url = "https://edition.cnn.com/world"
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.content, 'html.parser')
    articles = []

    for item in soup.select("h3.cd__headline a"):
        title = item.get_text(strip=True)
        link = item.get("href")
        if title and link:
            full_link = urljoin(url, link)
            articles.append({"title": title, "link": full_link, "source": "CNN"})

    print(f"CNN: {len(articles)} articles")
    return articles[:10]

# --- TechCrunch ---
def scrape_techcrunch():
    url = "https://techcrunch.com/"
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.content, 'html.parser')
    articles = []

    for item in soup.select("a.post-block__title__link"):
        title = item.get_text(strip=True)
        link = item.get("href")
        if title and link:
            articles.append({"title": title, "link": link, "source": "TechCrunch"})

    print(f"TechCrunch: {len(articles)} articles")
    return articles[:10]

# --- Nation Africa ---
def scrape_nation():
    url = "https://nation.africa/kenya"
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.content, 'html.parser')
    articles = []

    for item in soup.select("a.card-content-link"):
        title = item.get_text(strip=True)
        link = item.get("href")
        if title and link:
            full_link = urljoin(url, link)
            articles.append({"title": title, "link": full_link, "source": "Nation"})

    print(f"Nation: {len(articles)} articles")
    return articles[:10]

# --- KTN News ---
def scrape_ktn():
    url = "https://www.standardmedia.co.ke/ktnnews"
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.content, 'html.parser')
    articles = []

    for item in soup.select("a[href*='/ktnnews/']"):
        title = item.get_text(strip=True)
        link = item.get("href")
        if title and link:
            full_link = urljoin(url, link)
            articles.append({"title": title, "link": full_link, "source": "KTN News"})

    print(f"KTN: {len(articles)} articles")
    return articles[:10]

# --- Citizen Digital ---
def scrape_citizen():
    url = "https://citizen.digital/"
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.content, 'html.parser')
    articles = []

    for item in soup.select("div.top-stories a"):
        title = item.get_text(strip=True)
        link = item.get("href")
        if title and link:
            full_link = urljoin(url, link)
            articles.append({"title": title, "link": full_link, "source": "Citizen"})

    print(f"Citizen: {len(articles)} articles")
    return articles[:10]

# --- NTV Kenya ---
def scrape_ntv():
    url = "https://ntvkenya.co.ke/"
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.content, 'html.parser')
    articles = []

    for item in soup.select("a.title"):
        title = item.get_text(strip=True)
        link = item.get("href")
        if title and link:
            full_link = urljoin(url, link)
            articles.append({"title": title, "link": full_link, "source": "NTV"})

    print(f"NTV: {len(articles)} articles")
    return articles[:10]

# --- COMBINED FUNCTION ---
def get_all_articles():
    return (
        scrape_bbc() +
        scrape_aljazeera() +
        scrape_cnn() +
        scrape_techcrunch() +
        scrape_nation() +
        scrape_ktn() +
        scrape_citizen() +
        scrape_ntv()
    )
