# Asset generation tools (optional)

These scripts regenerate the images and resume used by the site. You only need them when the data or photo changes.
Run each script from inside this `tools/` folder, then copy the output into `assets/`.

| Script | Produces | Inputs it expects in this folder |
|---|---|---|
| `make_cutout.py` then `make_portrait.py` | `hero2.png` -> save as `assets/img/vikas-portrait.webp` | `assets/source/vikas-original.jpg` |
| `make_project_images.py` | `d1.jpg`, `d3.jpg`, `d4.jpg`, `d5.jpg` (dashboards and diagrams) | `practice.xlsx`, `customers.csv`, `orders.csv`, `products.csv` downloaded from the project repos |
| `make_resume.py` | `Vikas_Bhosale_Resume.pdf` -> copy to `assets/` | none |

Install dependencies with `pip install -r requirements.txt`.
Output names map to the site images as: `d1` = excel-retail-dashboard, `d3` = sql-retail-overview, `d4` = healthcare-platform-architecture, `d5` = healthcare-iot-pipeline.
