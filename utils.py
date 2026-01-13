def explain_astrology():
    return {
        "definition": "Astrology studies the influence of celestial bodies on human life.",
        "aspects": ["Zodiac signs", "Birth charts", "Planetary movements"],
        "applications": ["Cultural beliefs", "Personal guidance", "Entertainment"]
    }


def explain_photosynthesis():
    return {
        "definition": "Photosynthesis is the process by which plants make food using sunlight.",
        "aspects": ["Chlorophyll", "Sunlight", "Carbon dioxide"],
        "applications": ["Plant growth", "Oxygen production", "Food chains"]
    }


def explain_artificial_intelligence():
    return {
        "definition": "Artificial Intelligence enables machines to mimic human intelligence.",
        "aspects": ["Machine learning", "Automation", "Data processing"],
        "applications": ["Healthcare", "Education", "Smart assistants"]
    }


def explain_climate_change():
    return {
        "definition": "Climate change refers to long-term changes in Earth's climate.",
        "aspects": ["Global warming", "Greenhouse gases", "Extreme weather"],
        "applications": ["Environmental policies", "Sustainability planning", "Climate research"]
    }


def explain_cybersecurity():
    return {
        "definition": "Cybersecurity protects systems and data from digital attacks.",
        "aspects": ["Encryption", "Network security", "Threat detection"],
        "applications": ["Online banking", "Government systems", "Personal data protection"]
    }


def explain_blockchain():
    return {
        "definition": "Blockchain is a decentralized digital ledger technology.",
        "aspects": ["Decentralization", "Cryptography", "Transparency"],
        "applications": ["Cryptocurrency", "Supply chain", "Secure records"]
    }


def explain_machine_learning():
    return {
        "definition": "Machine learning allows systems to learn from data.",
        "aspects": ["Algorithms", "Training data", "Prediction models"],
        "applications": ["Recommendation systems", "Fraud detection", "Image recognition"]
    }


def explain_renewable_energy():
    return {
        "definition": "Renewable energy comes from natural sources that replenish over time.",
        "aspects": ["Solar", "Wind", "Hydropower"],
        "applications": ["Clean electricity", "Carbon reduction", "Sustainable development"]
    }


def explain_iot():
    return {
        "definition": "Internet of Things connects physical devices through the internet.",
        "aspects": ["Sensors", "Connectivity", "Automation"],
        "applications": ["Smart homes", "Healthcare monitoring", "Industrial automation"]
    }


def explain_space_exploration():
    return {
        "definition": "Space exploration studies outer space using advanced technology.",
        "aspects": ["Satellites", "Space missions", "Astronomy"],
        "applications": ["Scientific research", "Navigation", "Communication"]
    }


def explain_data_science():
    return {
        "definition": "Data science extracts insights from structured and unstructured data.",
        "aspects": ["Statistics", "Data analysis", "Visualization"],
        "applications": ["Business decisions", "Healthcare analytics", "Research"]
    }


def explain_genetics():
    return {
        "definition": "Genetics studies heredity and variation in living organisms.",
        "aspects": ["DNA", "Genes", "Inheritance"],
        "applications": ["Medical research", "Biotechnology", "Disease prediction"]
    }


def explain_economics():
    return {
        "definition": "Economics studies production, distribution, and consumption of resources.",
        "aspects": ["Supply and demand", "Markets", "Resources"],
        "applications": ["Policy making", "Business planning", "Financial analysis"]
    }


def explain_psychology():
    return {
        "definition": "Psychology studies human behavior and mental processes.",
        "aspects": ["Cognition", "Emotion", "Behavior"],
        "applications": ["Mental health", "Education", "Workplace productivity"]
    }


def explain_robotics():
    return {
        "definition": "Robotics involves designing, building, and operating robots.",
        "aspects": ["Sensors", "Control systems", "Automation"],
        "applications": ["Manufacturing", "Healthcare", "Space missions"]
    }


# 🔁 CONTROLLER FUNCTION (VERY IMPORTANT)
def explore_topic(topic):
    topic = topic.strip().lower()

    topic_map = {
        "astrology": explain_astrology,
        "photosynthesis": explain_photosynthesis,
        "artificial intelligence": explain_artificial_intelligence,
        "ai": explain_artificial_intelligence,
        "climate change": explain_climate_change,
        "cybersecurity": explain_cybersecurity,
        "blockchain": explain_blockchain,
        "machine learning": explain_machine_learning,
        "renewable energy": explain_renewable_energy,
        "internet of things": explain_iot,
        "iot": explain_iot,
        "space exploration": explain_space_exploration,
        "data science": explain_data_science,
        "genetics": explain_genetics,
        "economics": explain_economics,
        "psychology": explain_psychology,
        "robotics": explain_robotics
    }

    if topic in topic_map:
        return topic_map[topic]()

    # fallback (VERY IMPORTANT)
    return {
        "definition": f"{topic.title()} is a subject explored to understand its core concepts.",
        "aspects": [
            "Basic principles",
            "General understanding",
            "Core ideas"
        ],
        "applications": [
            "Educational learning",
            "Real-world discussions",
            "Knowledge building"
        ]
    }
