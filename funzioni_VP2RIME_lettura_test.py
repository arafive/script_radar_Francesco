from warnings import catch_warnings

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
    import h5py
    #import configparser as ConfigParser
    from configparser import ConfigParser
except:

    #----------------------------------------------------------------------------
    # Algorithm exception(s)
    print(' ATTENTION - Loading Library ... FAILED')
    print('Program will be interrupted')
    oVarProgram = traceback.format_exc()
    print('Error: ' + oVarProgram)
    print('Info error:', sys.exc_info()[0])
    iExitStatus = -1;
    sys.exit(iExitStatus) # exit the program
    

#Lettura volumi polari corretti
def ReadVPOdimCorr(a1sVar,a1dEs,sRootPME,sPathPME,sDate,iN_sweep,iNUM_CELLE_RAY,iAZmax):
    a3dZh=numpy.zeros([iAZmax,iNUM_CELLE_RAY,iN_sweep]);
    a3dZdr=numpy.zeros([iAZmax,iNUM_CELLE_RAY,iN_sweep]);
    a3dPhiCorrect=numpy.zeros([iAZmax,iNUM_CELLE_RAY,iN_sweep]);
    a3dVr=numpy.zeros([iAZmax,iNUM_CELLE_RAY,iN_sweep])-9999;
    a3dRho=numpy.zeros([iAZmax,iNUM_CELLE_RAY,iN_sweep])-9999;
    a3dKdpNat=numpy.zeros([iAZmax,iNUM_CELLE_RAY,iN_sweep]);
    if('#' in sPathPME):
        sPathPMEn=sPathPME[0:len(sPathPME)-1]
        sBar = '/'
        sTime = sDate[0:4] + sBar + sDate[4:6] + sBar + sDate[6:8]+sBar+'primaria/'
        sPathPME=os.path.join(sPathPMEn,sTime)
    iFVP=1; #1 VP presente
    #For Cycle on Variables
    for iV in range(0,len(a1sVar)):
        sVar=a1sVar[iV]
        iEs=a1dEs[iV] #Flag essential if =1
        #File da ARPAP di esempio
        #sName=sRootPME+sDate+'00'+sVar+'.h5'
        #sFile=os.path.join(sPathPME,sName)#Da levare in operativo
        #File da Selex
        #sName=sDate+'0500'+sVar+'.vol.h5'
        
        
        #Ciclo sui secondi perche i VP gematronik hanno questa resol
        iSecMax=20        
        for iSec in range(0,iSecMax+1):
            sSSec= "%02d" % (iSec)
            sNameGM=sDate+sSSec+'00'+sVar+'.vol.h5'
            sFileGM=os.path.join(sPathPME,sNameGM)
            iFc=os.path.isfile(sFileGM)
            if (iFc == True): #Trova il file, allora continua
                break
        #Se non ho trovato il file verifico se e non e essenziale ed eventualmente esco
        if(iSec==iSecMax):
            if(iEs==1):
                print([sNameGM+' is Essential, Not found; Exit Program'])
                iExitStatus = -1;
                iFVP=0; #1 VP presente
                return a3dZh,a3dZdr,a3dPhiCorrect,a3dVr,a3dRho,a3dKdpNat,iFVP
                #sys.exit(iExitStatus) # exit the program
            else:
                print([sNameGM+' Not Essential Not found; it will be not used'])
                continue
        sFile=sFileGM
        
       
        #Check if file exists
        iFc=os.path.isfile(sFile)
        if(iFc == False):
            if(iEs==1):
                print([sNameGM+' is Essential, Not found; Exit Program'])
                iExitStatus = -1;                
                sys.exit(iExitStatus) # exit the program
            else:
                print([sNameGM+' Not Essential Not found; it will be not used'])
                continue
            #continue
            
    #*********
        #Open HDF5 File
        file = h5py.File(sFile, 'r')
        for item in file.attrs.keys():
            print(item + ":", file.attrs[item])
        #For cycle on sweeps
        for iSweep in range(1,iN_sweep):
            dataSet='/dataset'+str(iSweep)+'/data1/data'
            dataWhere='/dataset'+str(iSweep)+'/where/elangle'
            #dEl=file[dataWhere][:]
        #Read matrix
            try:
                a2iData=file[dataSet][:]
                a2dData=numpy.array(a2iData,dtype=numpy.float32)
            except:
                print("sweep %d of %s not available" % (iSweep,sNameGM))
                continue
            
            iRay=numpy.size(a2iData, 1)
            print (iRay)
            iAz=numpy.size(a2iData, 0)
            print (iAz)
        
        # hf.items(). Shows a list of the elements in the base directory and their corresponding type.
        #gp1 = hf.get('group1'). Reads the information about 'group1' and stores it in gp1
        #gp1.items(). Shows a list of the elements in gp1 and their corresponding types (and shapes).
        #arr1 = np.array(gp1.get('dataset3')). Reads the information from 'dataset3' and 
        
        #file.close
        
        #Conversione da bit a variabili fisiche
            if(sVar=='dBZ' or sVar=='dBuZ'):
                a2dZ=ConvZ(a2dData)
                a3dZh[0:iAz,0:iRay,iSweep-1]=a2dZ
            elif(sVar=='ZDR' or sVar=='ZDRu'):
                a2dZ=ConvZdr(a2dData)
                a3dZdr[0:iAz,0:iRay,iSweep-1]=a2dZ            
            elif(sVar=='uPhiDP' or sVar=='uPhiDPu'):
                a2dZ=Phidp16(a2dData)
                a3dPhiCorrect[0:iAz,0:iRay,iSweep-1]=a2dZ
            elif(sVar=='V'):
                dNyquist=22.7;
                a2dZ= ConvVr(a2dData,dNyquist)
                a3dVr[0:iAz,0:iRay,iSweep-1]=a2dZ
            elif(sVar=='RhoHV' or sVar=='RhoHVu'):                
                a2dZ= ConvRho(a2dData)
                a3dRho[0:iAz,0:iRay,iSweep-1]=a2dZ
            elif(sVar=='KDP'):
                a2dZ=ConvKDP(a2dData)
                a3dKdpNat[0:iAz,0:iRay,iSweep-1]=a2dZ
        
        file.close
    
    return a3dZh,a3dZdr,a3dPhiCorrect,a3dVr,a3dRho,a3dKdpNat,iFVP


#Conversion from bit to Zh
def ConvZ(a2dZ):
    a2dZt=a2dZ
    a2dZt[a2dZt==255]=-99
    a2dZt[a2dZt<255]=a2dZ[a2dZ<255]*0.5-32
    a2dZ=a2dZt
    return a2dZ
def ConvZdr(a2dZ):
    a2dZt=a2dZ
    a2dZt[a2dZt==255]=-99
    a2dZt[a2dZt<255]=a2dZ[a2dZ<255]*3.01/64-3.01
    a2dZ=a2dZt
    return a2dZ
def ConvVr(a2dZ,dNyquist):    
    a2dZt=a2dZ
    a2dZt[a2dZt==255]=-99
    a2dZt[a2dZt<255]=(a2dZ[a2dZ<255]-128.0)/254.0*dNyquist
    a2dZ=a2dZt
    return a2dZ
def ConvRho(a2dZ):    
    a2dZt=a2dZ
    a2dZt[a2dZt==255]=-99
    a2dZt[a2dZt<255]=a2dZ[a2dZ<255]/255.0
    a2dZ=a2dZt
    return a2dZ
def Phidp(a2dZ):    
    a2dZt=a2dZ
    a2dZt[a2dZt==255]=-99
    a2dZt[a2dZt<255]=a2dZ[a2dZ<255]*180.0/255.0-90.0
    a2dZ=a2dZt
    return a2dZ
def Phidp16(a2dZ):    
    a2dZt=a2dZ
    a2dZt[a2dZt==65535]=-99    
    a2dZt[a2dZt<65535]=a2dZ[a2dZ<65535]*0.00549333-0.00549333
    a2dZt[a2dZ==0]=-99 
    a2dZ=a2dZt
    return a2dZ
def ConvKDP(a2dZ):
    a2dZt=a2dZ
    a2dZt[a2dZt==255]=-99
    a2dZt[a2dZt<255]=a2dZ[a2dZ<255]*0.078-10.078
    a2dZt[a2dZt<0]=0.0    
    a2dZ=a2dZt
    return a2dZ

