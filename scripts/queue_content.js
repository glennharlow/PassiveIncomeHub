const fs = require("fs");
const path = require("path");

const rootDir = path.resolve(__dirname, "..");
const cfg = JSON.parse(fs.readFileSync(path.join(rootDir, "config.json"), "utf8"));

async function buildContentQueue() {
  let quoteText = "Consistency compounds over time.";
  let quoteAuthor = "Passive Hub";

  try {
    const res = await fetch(cfg.free_apis_and_tools.zenquotes_free_api);
    if (res.ok) {
      const data = await res.json();
      if (Array.isArray(data) && data[0]) {
        quoteText = data[0].q;
        quoteAuthor = data[0].a;
      }
    }
  } catch (err) {
    console.log("Offline or rate-limited; using fallback prompt.");
  }

  const queueItem = {
    creator: cfg.creator_handle,
    quote: quoteText,
    author: quoteAuthor,
    obs_scene_folder: path.join(rootDir, "09_faceless_media", "obs_scenes"),
    created_at: new Date().toISOString()
  };

  const queueFile = path.join(rootDir, "09_faceless_media", "content_queue.json");
  fs.writeFileSync(queueFile, JSON.stringify(queueItem, null, 2));
  console.log("Wrote faceless content queue item:", queueFile);
}

buildContentQueue();
