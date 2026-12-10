import runpy
from pathlib import Path
from string import ascii_uppercase
from tkinter import filedialog
from unittest.mock import Mock,patch

import cv2


Application = runpy.run_path("Application.py")["Application"]
photo = Path(__file__).resolve().parent / "fixtures" / "hand-sign.jpg"
assert photo.is_file(), f"Missing test photo: {photo}"

camera = Mock()
camera.read.return_value = (False, None)

with patch.object(cv2, "VideoCapture", return_value=camera):
	app = Application()
	try:
		with patch.object(filedialog, "askopenfilename", return_value=str(photo)):
			app.open_image()

		assert app.image_mode, "The app did not enter photo mode"
		assert app.current_image2 is not None, "The procedd photo was not displayed"
		assert app.current_symbol in (*ascii_uppercase, "blank"), (
			f"Unexpected prediction: {app.current_symbol!r}"
		)
		print(f"Photo prediction smoke test passed. Predicted: {app.current_symbol}")
	finally:
		app.root.destroy()
