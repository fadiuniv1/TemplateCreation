# TemplateCreation

Image Template Creator is a small Tkinter app that makes social-media templates with your own logo, photos and contact text. It uses Pillow to draw the image.

## Getting started

You need Python 3 and pip (Tkinter is included with most Python installs; on Debian/Ubuntu install python3-tk). Check them with:

```bash
python --version
pip --version
```

Clone the repository and install the dependency:

```bash
git clone https://github.com/fadiuniv1/TemplateCreation.git
cd TemplateCreation
pip install -r requirements.txt
```

Run the app from the project directory:

```bash
python main.py
```

Select a logo and one or more photos, fill in the phone number, Instagram handle and text, then click **Create template**. Each run saves a new `template_with_information*.jpg` file so earlier templates are not overwritten.

## Built with

- Python
- Pillow (PIL) for image work
- tkinter for the UI

## Author

Fadi Abu Saleh (fadiuniv1)

## License

MIT. See `LICENSE`.

## Acknowledgments

The idea came from needing quick templates for social-media posts. The sample photos came from Pexels and are free for personal and commercial use.

