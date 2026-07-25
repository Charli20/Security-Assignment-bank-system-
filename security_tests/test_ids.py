from backend.security.ids import detect_intrusion, request_tracker


print("==============================")
print("IDS SECURITY TEST")
print("==============================")


# ======================================
# TEST 1 : Normal Request
# ======================================

print("\nTEST 1 : Normal User Activity")


ip = "192.168.1.20"


result = detect_intrusion(ip)


if result is False:

    print(
        "SUCCESS : Normal activity accepted"
    )

else:

    print(
        "FAILED : Normal activity blocked"
    )



# ======================================
# TEST 2 : Multiple Requests Attack
# ======================================

print("\nTEST 2 : Multiple Request Detection")


attack_ip = "192.168.1.200"


detected = False


for i in range(15):

    result = detect_intrusion(
        attack_ip
    )

    if result:

        detected = True



if detected:

    print(
        "SUCCESS : Intrusion detected"
    )

else:

    print(
        "FAILED : Attack not detected"
    )



# ======================================
# TEST 3 : Different IP Tracking
# ======================================

print("\nTEST 3 : Multiple IP Tracking")


ip1 = "10.0.0.10"
ip2 = "10.0.0.20"


result1 = detect_intrusion(ip1)
result2 = detect_intrusion(ip2)


if result1 is False and result2 is False:

    print(
        "SUCCESS : IPs tracked separately"
    )

else:

    print(
        "FAILED : IP tracking problem"
    )



# ======================================
# TEST 4 : Alert Only Once
# ======================================

print("\nTEST 4 : Duplicate Alert Prevention")


alert_count = 0


test_ip = "172.16.0.50"


for i in range(20):

    if detect_intrusion(test_ip):

        alert_count += 1



if alert_count == 1:

    print(
        "SUCCESS : Single alert generated"
    )

else:

    print(
        "FAILED : Multiple alerts generated"
    )



print("\n==============================")
print("IDS SECURITY TEST COMPLETED")
print("==============================")