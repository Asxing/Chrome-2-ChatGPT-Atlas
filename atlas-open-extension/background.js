const NATIVE_HOST = "com.openinatlas.host";

function isBlockedUrl(url) {
  return !url || url.startsWith("chrome://") || url.startsWith("about:");
}

async function openInAtlas() {
  const tabs = await chrome.tabs.query({ active: true, currentWindow: true });
  const tab = tabs && tabs[0];
  const url = tab && tab.url ? tab.url : "";

  if (isBlockedUrl(url)) {
    console.warn("Blocked or empty URL:", url);
    return;
  }

  console.log("Opening in Atlas:", url);
  chrome.runtime.sendNativeMessage(NATIVE_HOST, { url }, (response) => {
    if (chrome.runtime.lastError) {
      console.error("Native host error:", chrome.runtime.lastError.message);
      return;
    }
    console.log("Native host response:", response);
  });
}

chrome.commands.onCommand.addListener((command) => {
  if (command !== "open-in-atlas") return;
  openInAtlas();
});

chrome.action.onClicked.addListener(() => {
  openInAtlas();
});
