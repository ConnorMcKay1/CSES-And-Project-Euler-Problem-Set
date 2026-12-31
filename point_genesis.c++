/*
Connor M.
12/24/2026

Project Euler

Point Genesis
Problem 957

There is a plane on which all points are initially white, except three red points and two blue points.
On each day, every line passing through a red point and a blue point is constructed. Then every white point, where two different such lines meet, turns blue.

Let g(n) be the maximal possible number of blue points after n days.

For example, g(1) = 8 and g(2) = 28

Find g(16)


*/

// to run a c++ file (bash terminal): 
// --> g++ -std=c++20 -Wall -Wextra point_genesis.c++ -o test
// --> ./test
//
// to run and execute to terminal directly:
// -->  & "C:\msys64\ucrt64\bin\g++.exe" -std=c++20 -Wall -Wextra point_genesis.c++ -o test.exe; if ($?) { .\test.exe }


#include <iostream>

void number_printer(int random_number) {
    std::cout << "ENTERING: number_printer \n";

    std::cout << "Printing a random number:" << random_number << "\n";
}

void word_printer() {
    std::cout << "ENTERING: name_printer \n";

    std::string word;

    std::cout << "What word do you want to print out? ";
    std::cin >> word;

    std::cout << "The word you chose to print was: " << word;

}



// main runner function
int main() {
    //int random_number = 728319;


    //number_printer(random_number);
    word_printer();


    return 0;
}




