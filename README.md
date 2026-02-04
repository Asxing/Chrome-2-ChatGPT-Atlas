# Chrome to Atlas

Open the current Chrome tab in ChatGPT Atlas with a keyboard shortcut using a minimal Chrome extension plus a native messaging host on macOS.

## How It Works

- Chrome extension listens for a shortcut.
- Extension sends the current tab URL to a native host.
- Native host calls `open -b com.openai.atlas <url>` or falls back to `open -a "ChatGPT Atlas" <url>`.

## Requirements

- macOS
- Google Chrome (or Chromium-based Chrome that supports native messaging)
- ChatGPT Atlas installed in `/Applications/ChatGPT Atlas.app`

## Install

1. Load the extension
   - Open `chrome://extensions`
   - Enable Developer mode
   - Click `Load unpacked`
   - Select the `atlas-open-extension` folder

2. Set the shortcut
   - Go to `chrome://extensions/shortcuts`
   - Find `Open in Atlas`
   - Set to `Shift+Option+O`

3. Install the native host
   - Copy the Extension ID from `chrome://extensions`
   - Run:
     ```bash
     native-host/install_native_host.sh <EXTENSION_ID>
     ```

4. Test
   - Open any `https://` page
   - Press `Shift+Option+O`
   - The page should open in ChatGPT Atlas

## Troubleshooting

- If you see `Native host has exited`
  - Re-run `native-host/install_native_host.sh <EXTENSION_ID>`
  - Reload the extension in `chrome://extensions`

- If Atlas does not open
  - Confirm Atlas exists at `/Applications/ChatGPT Atlas.app`
  - Try running manually:
    ```bash
    open -a "ChatGPT Atlas" "https://example.com"
    ```

- Logs
  - The native host logs to `/tmp/atlas_opener.log`

## Uninstall

- Remove the extension from `chrome://extensions`
- Delete the native host files:
  ```bash
  rm -rf "$HOME/Library/Application Support/AtlasOpener"
  rm -f "$HOME/Library/Application Support/Google/Chrome/NativeMessagingHosts/com.openinatlas.host.json"
  ```

## Privacy

- All processing happens locally on your machine.
- No URLs are sent to any remote server.
- The only on-disk log is `/tmp/atlas_opener.log` (optional for debugging).

## Files

- `atlas-open-extension/` Chrome extension (Manifest v3)
- `native-host/` native messaging host + installer
