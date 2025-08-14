import logging
import os
from openai import AzureOpenAI
import dotenv

dotenv.load_dotenv()

logging.basicConfig(
    filename="test5-gpt5-verbosity-test.log",
    encoding='utf-8',
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Replace with your Azure OpenAI endpoint and API key
# we will ask some Deep Reasoning Question to the model and document the output in a log file !

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "")
api_key = os.getenv("OPENAI_API_KEY", "")
api_version = os.getenv("AZURE_OPENAI_API_VERSION", "")

if not endpoint or not api_key:
    logger.error("Missing Azure OpenAI endpoint or API key.")
    raise ValueError(
        "Please set the AZURE_OPENAI_ENDPOINT and OPENAI_API_KEY environment variables."
    )

modelname = "gpt-5-mini"
deployment_name = "gpt-5"

# Initialize the Azure OpenAI client

client = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=endpoint,
    api_key=api_key,
)

question_with_verbosity = (
    "generate a story about a rabbit escaping a lion with panchatantra as base in telugu, for a 5 year old ! add names of well known cartoon characters in the story"
)

logger.info(question_with_verbosity)
data = []

for verbosity in ["low", "medium", "high"]:
    logger.info("Sending {} verbosity ask to the model.".format(verbosity))
    response = client.responses.create(
        model="gpt-5-mini", input=question_with_verbosity, text={"verbosity": verbosity}
    )
    print(response)
    #logger.info(response)
    # Extract text
    output_text = ""
    for item in response.output:
        logging.info(item)

    usage = response.usage
    data.append(
        {
            "Verbosity": verbosity,
            "Sample Output": output_text,
            "Output Tokens": usage.output_tokens,
        }
    )


