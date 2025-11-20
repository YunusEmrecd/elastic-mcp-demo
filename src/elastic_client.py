from elasticsearch import Elasticsearch
from .config import ELASTIC_HOST, ELASTIC_USERNAME, ELASTIC_PASSWORD

class ElasticClient:
    def __init__(self):
        self.client = Elasticsearch(
            [ELASTIC_HOST],
            http_auth=(ELASTIC_USERNAME, ELASTIC_PASSWORD)
        )

    def search_documents(self, index_name, query, size=10):
        response = self.client.search(index=index_name, query=query, size=size)
        return response