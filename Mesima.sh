#!/bin/bash
cd /home/ion/projects/learning_shell
filesName=(*)
numOfFilesCounter=0
unset ionCounter && declare -a ionCounter
addToFileName="ion"
maxNumOfIon=0
placementOfMaxIon=0
for file in "${filesName[@]}"; do
	echo $file
	ionCounter+=( $(cat $file | grep -o "ion"| wc -l) )	
	mv $file $file$addToFileName
	echo ${ionCounter[$numOfFilesCounter]}
	((numOfFilesCounter++))
done
for ((i=0;i<$numOfFilesCounter;i++)); do
	if (( ionCounter[i] > maxNumOfIon )); then
		maxNumOfIon=${ionCounter[i]}
		placementOfMaxIon=$i
	fi
done
echo "The file name is: "  ${filesName[${placementOfMaxIon}]}

