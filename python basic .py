{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "51f1f138-893e-4166-893f-454e4ccf0ec1",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter the Number:  7\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Your Number is a prime !\n"
     ]
    }
   ],
   "source": [
    "num = int(input(\"Enter the Number: !\"))\n",
    "\n",
    "if num <= 1:\n",
    "    print(\"Please enter a number greater than 1\")\n",
    "else:\n",
    "    for i in range(2, int(num**0.5) + 1):\n",
    "        if num % i == 0:\n",
    "            print(\"Enter Number is not a prime !\")\n",
    "            break\n",
    "    else:\n",
    "        print(\"Your Number is a prime !\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "de21bdd4-f451-4c86-ba8c-11fbb1987c56",
   "metadata": {},
   "outputs": [],
   "source": [
    "import random \n",
    "Random = random.randint(1,10)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "32e4a440-abf2-4240-9715-828ef7fc66aa",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Please Enter the Number Between 1 to 10 : 6\n",
      "Please Enter the Number Between 1 to 10 : 3\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Better luck next time !\n",
      "Better luck next time !\n"
     ]
    }
   ],
   "source": [
    "user1=int(input(\"Please Enter the Number Between 1 to 10 :\"))\n",
    "user2=int(input(\"Please Enter the Number Between 1 to 10 :\"))\n",
    "if user1 == Random:\n",
    "    print(\"Your number is correct !\")\n",
    "else:  \n",
    "     print(\"Better luck next time !\")  \n",
    "if user2 == Random:      \n",
    "    print(\"Your number is correct !\")     \n",
    "else:\n",
    "    print(\"Better luck next time !\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "e4a45363-6deb-40ba-9ef3-6791e449c0cf",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "10201\n",
      "10609\n",
      "11025\n",
      "11449\n",
      "11881\n",
      "12321\n",
      "12769\n",
      "13225\n",
      "13689\n",
      "14161\n",
      "14641\n",
      "15129\n",
      "15625\n",
      "16129\n",
      "16641\n",
      "17161\n",
      "17689\n",
      "18225\n",
      "18769\n",
      "19321\n",
      "19881\n",
      "20449\n",
      "21025\n",
      "21609\n",
      "22201\n",
      "22801\n",
      "23409\n",
      "24025\n",
      "24649\n",
      "25281\n",
      "25921\n",
      "26569\n",
      "27225\n",
      "27889\n",
      "28561\n",
      "29241\n",
      "29929\n",
      "30625\n",
      "31329\n",
      "32041\n",
      "32761\n",
      "33489\n",
      "34225\n",
      "34969\n",
      "35721\n",
      "36481\n",
      "37249\n",
      "38025\n",
      "38809\n",
      "39601\n"
     ]
    }
   ],
   "source": [
    "for num in range(100,201):\n",
    "    if num % 2!= 0:\n",
    "        value=num**2\n",
    "        print(value)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "e50900bb-c61b-4901-9396-a4fe76bd831d",
   "metadata": {},
   "outputs": [],
   "source": [
    "from collections import Counter\n",
    "import re"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "3392b5fe-deeb-4787-99ea-f5a8b0c720fc",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      " jthe thte\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "'jthe':1\n",
      "'thte':1\n"
     ]
    }
   ],
   "source": [
    "usr_text=input()\n",
    "cleaning_txt=re.sub(r'[^\\w\\s]','',usr_text).lower()\n",
    "words=cleaning_txt.split()\n",
    "words_count=Counter(words)\n",
    "for words ,count in words_count.items():\n",
    "    print(f\"'{words}':{count}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "fea085c9-bc3d-428a-a845-626bb8be9fc7",
   "metadata": {},
   "outputs": [],
   "source": [
    "user_text = input()\n",
    "word_cleaning = re.sub(r'[%^*£/w/s]','',user_text).lower()\n",
    "if word_cleaning == word_cleaning[::-1]:\n",
    "    print('True !')\n",
    "else:\n",
    "    print('False !')"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "2353efbb-e5db-4664-a1ca-82cbf03f176e",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.3"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
