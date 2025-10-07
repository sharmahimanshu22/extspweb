#!/bin/bash
#BSUB -J mySerialJob                           # Job name
#BSUB -P acc_pejaverlab   # allocation account
#BSUB -q gpu                                  # queue
#BSUB -n 4                                            # number of compute cores = 1
#BSUB -R rusage[mem=8000]              # 8GB of memory
#BSUB -gpu num=1 -R v100
#BSUB -W 02:10                                   # walltime in HH:MM
#BSUB -o %J.stdout                              # output log (%J : JobID)
#BSUB -eo %J.stderr                             # error log
#BSUB -L /bin/bash                               # Initialize the execution environment

ml R
source ~/.ncbirc

cd /hpc/users/sharmh15/labhome/projects/mutpred2.0
python exTspFromFasta.py --input_fasta_file /hpc/users/sharmh15/www/extspwebserver/uploadedinputs/2025-09-22_18-27-09_upload.csv --outdir /hpc/users/sharmh15/www/extspwebserver/processedresults