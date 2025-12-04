def audit_access(entries, min_risk):
    result=[]
    for entry in entries:
        if entry=="":
            continue
        list_of_elements=entry.split()
        risk=list_of_elements[0][1:-1]
        if min_risk=='HIGH':
            if risk!=min_risk:
                continue
        elif min_risk=='MED':
            if risk=='LOW':
                continue
        splitted=entry.split("|")
        hh_mm=list_of_elements[1].split(':')
        h_m=hh_mm[:2]
        zone=splitted[-2]
        event_details=splitted[-1]
        entry=f"{risk} ({':'.join(h_m)}): {zone}-{event_details}"
        result.append(entry)
    return result


access_log = [
     "[LOW] 07:55:00 | Lobby | Employee badge scan.",
     "[MED] 08:05:12 | Server Room | Door held open too long.",
     "[LOW] 08:10:00 | Cafeteria | Vendor delivery.",
     "",
     "[HIGH] 19:30:45 | Executive Wing | Unidentified keycard used.",
     "[HIGH] 19:35:00 | Vault | Motion sensor triggered.",
     "[MED] 20:00:00 | Parking Garage | Gate malfunction."
]
print(audit_access(access_log,'MED'))
print(audit_access(access_log,'HIGH'))
