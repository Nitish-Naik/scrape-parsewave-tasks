import re
from firecrawl import Firecrawl
import os
import time
from dotenv import load_dotenv

# Load environment from .env (if present) and environment variables
load_dotenv()
api_key = os.getenv("FIRECRAWL_API_KEY")
if not api_key:
    raise SystemExit("FIRECRAWL_API_KEY not set. Add it to a .env file or export it in your environment.")

app = Firecrawl(api_key=api_key)

output_dir = "ideabrowser/ideas_page_wise"
os.makedirs(output_dir, exist_ok=True)

pattern = re.compile(r"\[\s*(.*?)\s*\]\(https://www\.ideabrowser\.com/idea/.*?\)", re.DOTALL)

for i in range(5, 123):
    print(f"Scraping page {i}...")

    try:
        data = app.scrape(
            f"https://www.ideabrowser.com/database?page={i}",
            only_main_content=True,
            formats=["markdown"]
        )

        markdown = data.get("markdown", "") if isinstance(data, dict) else str(data)

        # Extract only idea descriptions
        matches = pattern.findall(markdown)

        file_path = os.path.join(output_dir, f"{i}.md")

        with open(file_path, "w", encoding="utf-8") as f:
            for idx, idea in enumerate(matches, 1):
                f.write(f"### Idea {idx}\n\n")
                f.write(idea.strip() + "\n\n---\n\n")

        time.sleep(1)

    except Exception as e:
        print(f"Error on page {i}: {e}")

print("✅ Saved only idea text")



# from firecrawl import Firecrawl
# import os
# import time

# app = Firecrawl(api_key="fc-55393c47d514497c966083f5a8427454")


# # Create output directory
# output_dir = "ideabrowser/ideas_page_wise"
# os.makedirs(output_dir, exist_ok=True)

# for i in range(1, 3):  # pages 1 to 123
#     print(f"Scraping page {i}...")

#     try:
#         data = app.scrape(
#             f"https://www.ideabrowser.com/database?page={i}",
#             only_main_content=True,
#             max_age=172800000,
#             formats=["markdown"]
#         )

#         # Save as markdown file
#         file_path = os.path.join(output_dir, f"{i}.md")

#         with open(file_path, "w", encoding="utf-8") as f:
#             # If Firecrawl returns dict, extract markdown safely
#             if isinstance(data, dict) and "markdown" in data:
#                 f.write(data["markdown"])
#             else:
#                 f.write(str(data))

#         time.sleep(1)  # avoid rate limits

#     except Exception as e:
#         print(f"Error on page {i}: {e}")

# print("✅ All pages saved as .md files")