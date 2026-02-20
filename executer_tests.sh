#!/bin/bash
set -e

echo -e "\e[1;34m***************\e[0m"
echo -e "\e[1;32m**   Tests   **\e[0m"
echo -e "\e[1;34m***************\e[0m"
echo

for test in Tests/*.txt; do
        echo -e "\e[1;36m~~~ $test ~~~\e[0m"
		echo
		cat $test
        echo
        python3 main.py -f $test
        echo
done

echo -e "\e[1;34m************************\e[0m"
echo -e "\e[1;32m**    Tests random    **\e[0m"
echo -e "\e[1;34m************************\e[0m"
echo

for i in {1..5}; do
	for x in 4 6 8; do
    	python3 random_tests.py $x | tee /dev/tty | python3 main.py -i
		echo
	done
done

