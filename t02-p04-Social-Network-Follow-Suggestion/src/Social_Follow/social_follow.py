follows = {
    'asha': {'ravi', 'meena', 'kiran'},
    'ravi': {'meena', 'john'},
    'meena': {'john', 'kiran', 'priya'},
    'kiran': {'asha'},
}

user = 'asha'

def suggest_account(follows, user):

    already_following = follows.get(user, set())

    recommendations = {}

    for followee in already_following:

        if followee in follows:
            for candidate in follows[followee]:

                if candidate != user and candidate not in already_following:
                    recommendations[candidate] = recommendations.get(candidate,0) + 1

    ranked = sorted(
        recommendations.items(),
        key = lambda x : x[1],
        reverse = True
    )

    return ranked

result = suggest_account(follows, user)
print(result)



