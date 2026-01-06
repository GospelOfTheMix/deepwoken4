def shrine_of_order(stats):
    t=sum(stats.values());a=t//6
    return {k:a for k in stats}
