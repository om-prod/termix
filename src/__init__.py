"""
Made by OmProd
One-Man Productions

sources used for ANSI Documentation:
https://en.wikipedia.org/wiki/ANSI_escape_code
https://gist.github.com/fnky/458719343aabd01cfb17a3a4f7296797

Some ANSI Code uses in one library!
There's probably already one but still I am proud of this!

github: om-prod
youtube: @oneman_produce
"""
from ._exceptions import *
import sys

type GraphicRendition = str | tuple[str] | list[str]
type RGB = tuple[int, int, int]
type AnsiEscSeqCode = str
type Position = tuple[int, int]

class Cursor:
	def __init__(self, x:int | None=0, y:int | None=0) -> None:
		self._x_axis = x
		self._y_axis = y

		if self._x_axis < 0 or self._y_axis < 0:
			raise _exceptions.PositionNegativeError((self._x_axis, self._y_axis))

	def go(self) -> None:
		"""
		Points your Cursor to the given position.
		"""
		sys.stdout.write(self.getAnsi())

	def getAnsi(self) -> AnsiEscSeqCode:
		"""
		Returns the given Cursor Position's Ansi Code Sequence.
		"""
		return f"\033[{self._y_axis};{self._x_axis}f"

	@staticmethod
	def showCursor(TrueOrFalse:bool)->None:
		"""
		Make Cursor invisible or visible.
		"""
		if TrueOrFalse:
			sys.stdout.write("\033[?25h")
		else:
			sys.stdout.write("\033[?25l")
			
class Terminal:
	@staticmethod
	def clearScr() -> None:
		"""
		Clears entire Console.
		"""
		sys.stdout.write("\033[H\033[J")

	@staticmethod
	def clear() -> None:
		"""
		Clears entire line.
		"""
		sys.stdout.write("\033[K")

	@staticmethod
	def lclear() -> None:
		"""
		Clears left-side of from Cursor
		"""
		sys.stdout.write("\033[1K")

	@staticmethod
	def rclear() -> None:
		"""
		Clears right-side of from Cursor
		"""
		sys.stdout.write("\033[0K")

class Ansi:
	# Private Function
	def __check_rgb_values(RGBValue:RGB) -> None:
		"""
		Not to be used, this function is for: 
		textColor() and bgColor()
		"""
		r, g, b = RGBValue[0], RGBValue[1], RGBValue[2]
		if (not (r >= 0 and r <= 255) 
		or not (g >= 0 and g <= 255) 
		or not (b >= 0 and b <= 255)): 
			raise RGBValueError(RGBValue)

	@staticmethod
	def reset() -> AnsiEscSeqCode: 
		"""
		Returns the Ansi Reset-All-Modes Code.
		Modes includes Graphical Rendition, and Colors.
		Use this to avoid leaking.
		"""
		return "\033[0m"

	@staticmethod
	def textColor(RGBValue:RGB | None=(255, 255, 255)) -> AnsiEscSeqCode:
		"""
		Returns the Ansi Code Sequence of the Color.
		Background Color uses: 48;2
		Foreground Color uses: 38;2
		"""
		Ansi.__check_rgb_values(RGBValue)
		return f"\033[38;2;{RGBValue[0]};{RGBValue[1]};{RGBValue[2]}m"

	@staticmethod
	def bgColor(RGBValue:RGB | None=(0, 0, 0)) -> AnsiEscSeqCode:
		"""
		Returns the Ansi Code Sequence of the Color.
		Background Color uses: 48;2
		Foreground Color uses: 38;2
		"""
		Ansi.__check_rgb_values(RGBValue)
		return f"\033[48;2;{RGBValue[0]};{RGBValue[1]};{RGBValue[2]}m"

	@staticmethod
	def graphicMode(graphicModes: GraphicRendition) -> AnsiEscSeqCode:
		"""
		Returns the Ansi Code Sequence of Graphical Modes.
		This method was supposed toE use *args but had problems.
		"""
		ansi_modes = {"bold":1, "dim":2, "italic":3, 
		 			  "underline":4, "blink":5, "reverse":7, 
		 			  "strike":9}
		used_modes = []
		
		if type(graphicModes) == str:
			if graphicModes not in ansi_modes:
				raise ModeNotApplicable(mode, 
				    [mode for mode in ansi_modes.keys()])
			return f"\033[{ansi_modes.get(graphicModes)}m"
		
		for mode in graphicModes:
			if mode not in ansi_modes:
				raise ModeNotApplicable(mode, 
				    [mode for mode in ansi_modes.keys()])
			else:
				used_modes.append(ansi_modes.get(mode))

		ansi_std = "\033["
		for mode in used_modes:
			if len(ansi_std) == 2:
			# checks if it's the starting sequence.
			# For some reason the len of ansi_std is 2
			# Yes, two, not five..
				ansi_std = ansi_std + str(mode)
			else:
			# If there's already a value
			# append the mode but seperate with ';'
				ansi_std = ansi_std + ";" + str(mode)

		return ansi_std+'m'

class Text:
	def __init__(self, text:str,
		x:int | None=0, y:int | None=0,
		graphicModes: GraphicRendition | None=None,
		textColor: RGB | None=(255, 255, 255),
		bg_Color: RGB | None=None) -> None:
		"""
		Use this Text Object, if using the Ansi Class takes alot of lines.
		The y_axis and x_axis uses one-base counting not zero-base
		"""

		if "\n" in str(text):
			# Yeah this is fixable but I'm lazy to do it
			raise NewLineError

		self._x_axis = x
		self._y_axis = y
		self._cursor = Cursor(self._x_axis, self._y_axis).getAnsi()
		self._reset_mode = Ansi.reset()

		_modes = Ansi.graphicMode(graphicModes) if graphicModes else ""
		_txt_color = Ansi.textColor(textColor)
		_bg_color = Ansi.bgColor(bg_Color) if bg_Color else ""

		self._text = (_bg_color+_txt_color+_modes+str(text))

	def remove(self) -> None :
		"""
		Removes the text from the Console
		"""
		clear_code = "\033[0K"
		self._text = clear_code

	def getPos(self) -> Position:
		"""
		Returns the position in a Tuple -> (x, y)
		"""
		return (self._x_axis, self._y_axis)

	def str(self) -> str:
		"""
		Returns the Text Object
		"""
		return self._cursor+self._text+self._reset_mode

	def write(self) -> None:
		"""
		Writes the Text Object to Console
		"""
		print(self._cursor+self._text+self._reset_mode)
	
	def __add__(self, string) -> str:
		# Check if .remove() hasn't been used
		if "\033[0K" not in self._text:
			return self._cursor+self._text+string+self._reset_mode
		else:
			return self._cursor+self._text
