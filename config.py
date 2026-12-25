API_SEARCH_URL = "https://all.api.radio-browser.info/json/stations/search"
API_TOPCLICK_URL = "https://all.api.radio-browser.info/json/stations/topclick"
API_TOPVOTE_URL = "https://all.api.radio-browser.info/json/stations/topvote"


common_params = {
    "API_URL": API_SEARCH_URL,
    "order": "votes",
    #"is_https": "false",
    "hidebroken": "true",
    #"codec": "MP3",
    #"limit": 5000,
    "limit": 2000,
}


stations_list = {
    "top_votes": {
        "API_URL": API_TOPVOTE_URL,
        "hidebroken": "true",
        "limit": 1000
    },
    "top_click": {
        "API_URL": API_TOPCLICK_URL,
        "hidebroken": "true",
        "limit": 1000
    },
    "country_es": {
        "countrycode": "ES",
        **common_params,
    },
    "lang_es": {
        "language": "es",
        **common_params,
    },
    "tag_dance": {
        "tag": "dance",
        **common_params,
    },
    "tag_90s": {
        "tag": "90s",
        **common_params,
    },
    "country_us": {
        "countrycode": "US",
        **common_params,
    },
    "lang_en": {
        "language": "en",
        **common_params,
    },
    "country_fr": {
        "countrycode": "FR",
        **common_params,
    },
    "country_kr": {
        "countrycode": "KR",
        **common_params,
    },
    "tag_kpop": {
        "tag": "kpop",
        **common_params,
    }
}
