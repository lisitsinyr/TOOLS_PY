"""diskINFO.py"""
# -*- coding: UTF-8 -*-
__annotations__ = """
 =======================================================
 Copyright (c) 2024
 Author:
     Lisitsin Y.R.
 Project:
     SCRIPTS_PY
 Module:
     diskINFO.py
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

PROJECTS_LYR = r'D:\PROJECTS_LYR\ДИСКИ\__DISK_INFO'

#------------------------------------------
# FuncDir ()
#------------------------------------------
def FuncDir (ADirectory: str, APathDest: str):
    """FuncDir"""
#beginfunction
    global _FileINFO

    # Lstat = os.stat(ADirectory)
    # LAttr = (LUFile.GetFileAttr (ADirectory))
    # LDirSize = LUFile.GetDirectoryTreeSize (ADirectory)
    # LDirDateTime = LUFile.GetDirDateTime (ADirectory)
    # s = f'{LDirDateTime[2]:%d.%m.%Y  %H:%M} {LDirDateTime[3]:%d.%m.%Y  %H:%M} {LDirSize:d}'
    Lspisok = ADirectory.split('\\')
    # print(Lspisok)

    # $RECYCLE.BIN
    # System Volume Information

    LDirectory = Lspisok[-1]
    s = '  '*LUFileUtils.GLevel+''+LDirectory
    _FileINFO.write (s + "\n")

    LULog.LoggerAdd (LULog.LoggerAPPS, LULog.TEXT, s)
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

def get_volume_label(drive: str) -> str:
    """drive вида 'C:\\'"""
# beginfunction
    name_buf = ctypes.create_unicode_buffer(261)
    fs_buf   = ctypes.create_unicode_buffer(261)
    serial   = wintypes.DWORD()
    maxlen   = wintypes.DWORD()
    flags    = wintypes.DWORD()

    ok = ctypes.windll.kernel32.GetVolumeInformationW(
        ctypes.c_wchar_p(drive),
        name_buf, len(name_buf),
        ctypes.byref(serial),
        ctypes.byref(maxlen),
        ctypes.byref(flags),
        fs_buf, len(fs_buf),
    )
    return name_buf.value if ok else ""
#endfunction

def getINFO(Drive: str):
    """ getINFO """
# beginfunction
    global _FileINFO

    Drive_volume_label = get_volume_label (Drive)

    FileINFO = pathlib.Path (PROJECTS_LYR+'\\'+Drive_volume_label+'.txt')
    print(FileINFO)

    if not FileINFO.exists ():
        print (FileINFO, "не Существует")

        _FileINFO = FileINFO.open ("a", encoding="utf-8")

        # # Добавление
        # with FileINFO.open ("a", encoding="utf-8") as f:
        #     f.write ("Ещё строка\n")

        usage = psutil.disk_usage (Drive)
        Drive_usage_total = usage.total
        Drive_usage_free = usage.free

        # s = f"{Drive} {Drive_volume_label} — всего: {Drive_usage_total / 1e9:.1f} GB:", f"свободно: {Drive_usage_free / 1e9:.1f} GB"

        s = '='*100
        print(s)
        _FileINFO.write (s + "\n")

        s = f"{Drive} {Drive_volume_label}"
        print(s)
        _FileINFO.write (s+"\n")

        s = f"    всего:    {Drive_usage_total:_}"
        print(s)
        _FileINFO.write (s+"\n")

        s = f"    свободно: {Drive_usage_free:_}"
        print(s)
        _FileINFO.write (s+"\n")

        s = '='*100
        print(s)
        _FileINFO.write (s + "\n")

        LDirectory = Drive
        if not LUFile.DirectoryExists(LDirectory):
            print ('diskINFO: ', LDirectory, 'not exist...')
        else:
            try:
                LUFileUtils.__ListDir (LDirectory, GMask,
                               True, '', 'CONSOLE', 0, FuncDir, FuncFile)
            except PermissionError:
                pass
        #endif

        _FileINFO.close()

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
    LArg = LArgParser.ArgParser.add_argument ('Drive', nargs="?", type = str, default='', help = 'Drive')
    Largs = LArgParser.parse_args ()
    LDrive = Largs.Drive

    LULog.LoggerAdd (LULog.LoggerAPPS, LULog.TEXT, f'{LDrive=}')

    if LDrive == '':
        for p in psutil.disk_partitions ():
            _Drive = p.device
            getINFO (_Drive)
    else:
        getINFO (LDrive+":\\")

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
