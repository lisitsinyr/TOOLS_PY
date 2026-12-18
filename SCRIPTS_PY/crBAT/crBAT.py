"""crBAT.py"""
# -*- coding: UTF-8 -*-
__annotations__ = """
 =======================================================
 Copyright (c) 2024
 Author:
     Lisitsin Y.R.
 Project:
     SCRIPTS_PY
 Module:
     crBAT.py
 =======================================================
"""

#------------------------------------------
# БИБЛИОТЕКИ python
#------------------------------------------
import logging
import psutil
import pathlib
import ctypes
from ctypes import wintypes

#------------------------------------------
# БИБЛИОТЕКИ сторонние
#------------------------------------------

#------------------------------------------
# БИБЛИОТЕКА LU
#------------------------------------------
import lyrpy.LUConst as LUConst
import lyrpy.LULog as LULog
import lyrpy.LUFile as LUFile
import lyrpy.LUParserARG as LUParserARG
import lyrpy.LUFileUtils as LUFileUtils
from lyrpy.LUFileUtils import GMask

#------------------------------------------
#CONST
#------------------------------------------

#------------------------------------------
# FuncDir ()
#------------------------------------------
def FuncDir (ADirectory: str, APathDest: str):
    """FuncDir"""
#beginfunction
    global _FileINFO_BAT
    global _FileINFO_TXT

    # Lstat = os.stat(ADirectory)
    # LAttr = (LUFile.GetFileAttr (ADirectory))
    # LDirSize = LUFile.GetDirectoryTreeSize (ADirectory)
    # LDirDateTime = LUFile.GetDirDateTime (ADirectory)
    # s = f'{LDirDateTime[2]:%d.%m.%Y  %H:%M} {LDirDateTime[3]:%d.%m.%Y  %H:%M} {LDirSize:d}'
    Lspisok = ADirectory.split('\\')
    # print(Lspisok)

    LDirectory = Lspisok[-1]
    LULog.LoggerAdd (LULog.LoggerAPPS, LULog.TEXT, LDirectory)

    s1 = '**'+LDirectory+'**'
    _FileINFO_TXT.write (s1 + "\n")
    s2 = 'mkdir  "'+LDirectory+'"'
    _FileINFO_BAT.write (s2 + "\n")

#endfunction

#------------------------------------------
# FuncFile ()
#------------------------------------------
def FuncFile (AFileName: str, APathDest: str):
    """FuncFile"""
#beginfunction
    # lyrpy.LUFile.SetFileAttr (AFileName, Lflags, True)
    # LULog.LoggerAdd (LULog.LoggerAPPS, LULog.TEXT, f'GFileName = {GFileName}')
    # Lstat = os.stat(AFileName)
    # LAttr = LUFile.GetFileAttr(AFileName)
    # Lflags = stat.FILE_ATTRIBUTE_SYSTEM | stat.FILE_ATTRIBUTE_HIDDEN | stat.FILE_ATTRIBUTE_READONLY
    # LFileSize = LUFile.GetFileSize (AFileName)
    # LFileDateTime = LUFile.GetFileDateTime (AFileName)
    # s = f'...{LFileDateTime[2]:%d.%m.%Y  %H:%M} {LFileDateTime[2]:%d.%m.%Y  %H:%M} {LFileSize:d}'
    # LFileDirectory = LUFile.GetFileDir(AFileName)
    # LFileDirectory = LUFile.ExtractFileName(LFileDirectory)
    # s = f'{LFileDirectory:s}'
    # LULog.LoggerAdd (LULog.LoggerAPPS, LULog.TEXT, s)
    pass
#endfunction

def getINFO(Directory: str):
    """ getINFO """
# beginfunction
    global _FileINFO_BAT
    global _FileINFO_TXT

    LFileINFO_BAT = pathlib.Path (Directory+'\\'+'cr.bat')
    print(LFileINFO_BAT)
    if pathlib.Path.is_file (LFileINFO_BAT):
        pathlib.Path (LFileINFO_BAT).unlink ()
    _FileINFO_BAT = LFileINFO_BAT.open ("a", encoding="cp1251")

    LFileINFO_TXT = pathlib.Path (Directory+'\\'+'cr.txt')
    print(LFileINFO_TXT)
    if pathlib.Path.is_file (LFileINFO_TXT):
        pathlib.Path (LFileINFO_TXT).unlink ()
    _FileINFO_TXT = LFileINFO_TXT.open ("a", encoding="cp1251")

    try:
        LUFileUtils.__ListDir (Directory, GMask,
                       False, '', 'CONSOLE', 0, FuncDir, FuncFile)
    except PermissionError:
        pass

    _FileINFO_BAT.close()
    _FileINFO_TXT.close()

#endfunction

#------------------------------------------
# MAIN
#------------------------------------------
def main ():
    """main"""
#beginfunction
    # LUConst.SET_CONST(__file__)
    LUConst.SET_LIB(__file__)

    LULog.STARTLogging (LULog.TTypeSETUPLOG.tslINI, 'console',
                        LUConst.GDirectoryLOG, LUConst.GFileNameLOG,
                        LUConst.GFileNameLOGjson)
    LULog.LoggerTOOLS.level = logging.INFO

    LArgParser = LUParserARG.TArgParser (description = 'Параметры', prefix_chars = '-/')
    # LArg = LArgParser.ArgParser.add_argument ('Directory', type = str, help = 'Directory')
    LArg = LArgParser.ArgParser.add_argument ('Directory', nargs="?", type = str, default='', help = 'Directory')
    Largs = LArgParser.parse_args ()
    LDirectory = Largs.Directory

    LULog.LoggerAdd (LULog.LoggerAPPS, LULog.TEXT, f'{LDirectory=}')

    if LDirectory == '':
        Lcurrent_dir = pathlib.Path.cwd ()
        LDirectory = str (Lcurrent_dir)

    LULog.LoggerAdd (LULog.LoggerAPPS, LULog.TEXT, f'{LDirectory=}')

    getINFO (LDirectory)

    LULog.STOPLogging ()

#endfunction

#------------------------------------------
#
#------------------------------------------
#beginmodule
if __name__ == "__main__":
    main()
#endif

#endmodule
