#!/bin/bash
# par.sh prefixe extra-json "scenes…" port… : repartit les scenes sur plusieurs navigateurs, attend la fin
O=$1;X=$2;L=($3);shift 3;P=($@);N=${#P[@]};for i in ${!P[@]};do l="";for((k=i;k<${#L[@]};k+=N));do l="$l ${L[k]}";done;[ -n "$l" ] && ./survey.sh ${P[i]} $O "$l" "$X" 2>&1 | sed 's/warning: \[[^"]*"/"/g' | cut -c1-600 & done;wait
