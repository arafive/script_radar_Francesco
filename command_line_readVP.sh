#!/bin/bash -e

#-----------------------------------------------------------------------------------------
# Script information
script_name='Read VP'
script_version="1.0.0"
script_date='2025/09/03'

script_folder='/home/franesco/PycharmProjects/Test/'
src_folder=$script_folder'src/'

virtual_env_folder='/home/user/fp_libs_python3/bin/'
virtual_env_name='virtualenv_python3'

virtual_env_folder='/home/franesco/PycharmProjects/VisualizzaSettepaniRadar/venv/bin/'
virtual_env_name='venv'

script_file='Main_read_VP.py'

#-----------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------------
# Get time information
d=$(date -u +"%Y-%m-%d %H")
#-----------------------------------------------------------------------------------------

#----------------------------------------------------------------------------------------
# Add path to pythonpath
export PYTHONPATH="${PYTHONPATH}:$script_folder:$src_folder"
# Activate virtual env
export PATH=$virtual_env_folder:$PATH
source activate $virtual_env_name
#-----------------------------------------------------------------------------------------

#----------------------------------------------------------------------------------------
# Launch script
python3 ${script_folder}${script_file}
#----------------------------------------------------------------------------------------

#----------------------------------------------------------------------------------------
# Terminate    
echo " ==> "$script_name" (Version: "$script_version" Release_Date: "$script_date")"
echo " ==> ... END"
echo " ==> Bye, Bye"
echo " ==================================================================================="
#----------------------------------------------------------------------------------------

