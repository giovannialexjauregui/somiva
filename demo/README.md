# Offline sleep demo

Ask "How did I sleep last night?" and get an answer on your own computer, with the internet off.

![goose answering with the Wi-Fi off](offline-demo.gif)

This is a first demo. **All the health data in it is made up.** It is not a medical device and gives no medical advice.

## What happens when you ask

1. **goose** (a free, open-source AI agent) reads your question, using a small AI model on your computer.
2. It asks the **connector** (`connector.py`) to look up your sleep.
3. The connector opens the **vault** (`vault.locked`), an encrypted file, in memory only.
4. Ordinary code (`answers.py`) finds the record and does any math. The AI does not do the math.
5. goose tells you the answer and which record it came from. If there is no record, the connector says so.

## Set it up on Windows

1. Install Python 3.11 or newer.
2. Double-click `1-setup.bat`. It ends by showing the answer without any AI, and a line to copy.
3. Install goose Desktop. In Settings, Local Inference, download **Gemma 4 E4B** (Q4_K_M). The demo reuses that file.
4. In goose, open Extensions, Add custom extension. Choose Standard IO, name it `vault`, and paste the line as the Command.
5. Turn off goose's other extensions, including Developer, so the vault is the only thing it can use.
6. Close goose, then double-click `3-open-goose.bat`. The first time, it downloads llama.cpp (31 MB). It runs the model on your graphics card and opens goose connected to it. Leave the minimized window open.
7. Ask one warm-up question. Then open a new chat, turn Wi-Fi off, and ask: **How did I sleep last night?**

Always open goose with `3-open-goose.bat` for this demo. On the PC it was tested on (an RTX 2080 Super, 8 GB), goose's own setup ran the model on the processor and hadn't finished an answer after about 10 minutes. This way took about 10 seconds.

On another day, run `2-refresh-today.bat` first, so "last night" has a record.

## Good questions to try

- How did I sleep last night?
- What was my average sleep this week?
- Show me my sleep, meals and energy side by side for the last 7 days.
- How did I sleep on 2020-01-01? (There is no record, and it should say so.)

Open the tool details in goose to see that the answer came from the vault and not from a guess.

## What this demo does not do yet

- goose also sends the model a list of any AI skills it finds on your computer. They stay on the computer, but they add reading time.
- The key (`vault.key`) sits next to the vault. Anyone with both files can open it. The real version needs a proper unlock.
- The connector blocks its own internet access. It does not control goose, so turn Wi-Fi off to test the whole thing.
- A small AI can still word something wrongly. Check it against `python ask.py sleep`.
- It does not read real devices or Apple Health.

## Check it

`pip install pytest`, then `python -m pytest`.

MIT license, see [`LICENSE`](../LICENSE).
