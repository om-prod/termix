class ModeNotApplicable(Exception):
	def __init__(self, given_mode:str, available_modes:list[str])-> None: 
		super().__init__(f"""
==================================================================			
[MODE-ERROR]: Given Mode:'{given_mode}', Mode not applicable.
Available Modes: {available_modes}""")

class RGBValueError(Exception):
	def __init__(self, values: tuple[int, int, int])-> None:
		super().__init__(f"""
==================================================================
[RGB-ERROR]: There was an error whilst parsing the given RGB value: {values}""")

class NewLineError(Exception):
	def __init__(self)-> None:
		super().__init__("""
==================================================================
[NEWLINE-ERROR] Cannot have New-Line Escape Code in Text (Easy fix but screw fixing it myself, fix it yourself)""")

class PositionNegativeError(Exception):
	def __init__(self, pos: tuple[int, int])-> None:
		super().__init__(f"""
==================================================================
[POSITION-ERROR] {pos}, contains negative numbers. Failed to parse.""")