# Animation notebook assets and runtime

`A.30-Animation-in-Jupyter-Notebooks.ipynb` expects the following local input:

```text
timelapse_images/
  2017.png
  2018.png
  2019.png
  ...
```

The tracked repository does not currently contain `timelapse_images/`. Supply images only when you have permission to use them. The notebook sorts PNG filenames lexically and currently labels frames as consecutive years beginning in 2017, so use four-digit year filenames with no missing years or update the frame-to-year mapping.

Python packages: Matplotlib and Pillow (IPython/Jupyter is required for notebook display). MP4 export requires FFmpeg installed and discoverable by Matplotlib. Validate the writer before running the full animation:

```python
import matplotlib.animation as animation
print(animation.writers.is_available("ffmpeg"))
```

Do not claim an animation was generated until the output file exists and can be opened.
