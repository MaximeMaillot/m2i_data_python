def add_client(waiting_list: list, client: dict) -> int:
    if client["is_vip"]:
        for idx, wl_client in enumerate(waiting_list):
            if not wl_client["is_vip"]:
                waiting_list.insert(idx, client)
                return idx
        waiting_list.append(client)
        return len(waiting_list) - 1
    else:
        waiting_list.append(client)
        return len(waiting_list) - 1


def handle_client(waiting_list: list) -> dict | None:
    if len(waiting_list):
        client = waiting_list.pop(0)
        return client
    return None


def main():
    waiting_list = []
    print(add_client(waiting_list, {"nom": "Philippe", "is_vip": False}))
    print(add_client(waiting_list, {"nom": "Philippe but VIP", "is_vip": True}))
    print(add_client(waiting_list, {"nom": "Lady gg", "is_vip": True}))
    print(handle_client(waiting_list))
    print(add_client(waiting_list, {"nom": "Dan", "is_vip": False}))
    print(add_client(waiting_list, {"nom": "Michel", "is_vip": False}))
    print(waiting_list)


if __name__ == "__main__":
    main()
