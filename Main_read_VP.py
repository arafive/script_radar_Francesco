
# -------------------------------------------------------------------------------------
# Method For Rain Estimation
def Main_read_VP(
        sDate='sDate'
):
    from math import fabs
    from numpy import size



    #----------------------------------------------------------------------------
    # Versioning
    sProgramVersion = '1.0.0'
    sProjectName = 'PROJECT RADAR SETTEPANI'
    #----------------------------------------------------------------------------

    
    dNull=-9999
    try:

        #----------------------------------------------------------------------------
        # Complete libraries
        import numpy
        import os
        import os.path
        import time
        import traceback
        import sys
        import argparse
        import imp
        import datetime
        import string
        import math
        import scipy.io
        import shutil
        #import configparser
        from array import array

        #Python functions
        import funzioni_VP2RIME_lettura_test

    except:

        #----------------------------------------------------------------------------
        # Algorithm exception(s)
        print('['+sProjectName+'] ATTENTION - Loading Library ... FAILED')
        print('Program will be interrupted')
        oVarProgram = traceback.format_exc()
        print('Error: ' + oVarProgram)
        print('Info error:', sys.exc_info()[0])
        iExitStatus = -1;
        sys.exit(iExitStatus) # exit the program


    #Matrici necessarie
    #Moments in VP, used to build file name
    a1sVar=['dBZ','ZDRu','uPhiDPu','V','RhoHVu']
    #Essential moments=1, other 0
    a1dEs=array("i",[1,1,1,1,0])

    #Lettura info ini file dove trovo le info necessarie
    iAZmax=360
    iNUM_CELLE_RAY=690
    iN_sweep=8
    sPathPMEcor="/home/franesco/user/Downloads/vm_shared_folder/eventi/Settepani/VolumiPolari/primaria"
    sRootPME=""

    #Lettura Volume Polare Pulito in ODIM Format
    a3dZh,a3dZdr,a3dPhiCorrect,a3dVr,a3dRho,a3dKdpNat,iFVP=funzioni_VP2RIME_lettura_test.ReadVPOdimCorr(a1sVar,a1dEs, sRootPME, sPathPMEcor, sDate, iN_sweep, \
                                            iNUM_CELLE_RAY, iAZmax)
  
    #Se VP Vuoti, esco dal programma
    dMaxZ=numpy.nanmax(numpy.nanmax(numpy.nanmax(a3dZh)))
    if(dMaxZ<2):
        print('Volumi polari vuoti per %s, Esco')
        iExitStatus=-1
        sys.exit(iExitStatus)


    #Salvare el leggere matrici in formato Matlab

    scipy.io.savemat('TestZ.mat', {'a3dZh':a3dZh})
    del a3dZh
    Xs=scipy.io.loadmat('TestZ.mat')
    a3dZh=Xs['a3dZh']



    # ----------------------------------------------------------------------------
    # Call script from external library
if __name__ == "__main__":

    sDate = '202507150850'
    Main_read_VP(sDate=sDate)
    print('ciao')
    # ----------------------------------------------------------------------------

        
        
