BASE_URL = "https://docs.redhat.com/en/documentation/red_hat_openstack_platform/17.1/html/deploying_red_hat_openstack_platform_at_scale/assembly-recommended-specifications-for-your-large-openstack-deployment_recommendations-large-deployments"
LOGIN_URL = "https://sso.redhat.com/auth/realms/redhat-external/protocol/openid-connect/auth?client_id=customer-portal&redirect_uri=https%3A%2F%2Faccess.redhat.com%2Fservices%2Fprimer%2Fsession%2Fscribe%2F%3FredirectTo%3Dhttps%253A%252F%252Faccess.redhat.com%252Fsearch%252F%253Fq%253Dlogin%2526documentKind%253DSolution%252526Article&state=1ff86356-e596-4d2a-8549-ee255b537611&response_mode=fragment&response_type=code&scope=roles%20openid%20api.graphql%20api.ask_red_hat&nonce=97d2ae25-11b5-468b-88eb-6d56be909e20"

USERNAME = "sourav1mitra"
PASSWORD = "Redhat@123"

CHROMA_DB_DIR = "./chroma_db"
COLLECTION_NAME = "redhat_docs"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL = "mistral"

CHUNK_SIZE = 800
CHUNK_OVERLAP = 100
MAX_PAGES = 200
