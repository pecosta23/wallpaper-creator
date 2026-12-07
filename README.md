# Wallpaper Creator

Small CLI that turns a text prompt into a wallpaper **at the exact resolution of your screen**, using the Stability AI image API.

## Why

Chat assistants can generate images, but not at an arbitrary width × height. Calling the image API directly is faster and gives full control of the size.

## Run it

```bash
pip install requests
export key=<your Stability AI key>
python main.py   # asks for width, height and a description, saves wallpaper.png
```

## Stack

Python · requests · Stability AI (Stable Image Core)
