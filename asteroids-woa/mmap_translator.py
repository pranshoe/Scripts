import fdt, sys
dt = fdt.parse_dtb(open(sys.argv[1], 'rb').read())

HOB = {0:'AddMem', 1:'AddDev', 4:'NoHob', 9:'NoMap', 10:"AddMem"}
RT  = {0:'SYS_MEM', 1:'MMAP_IO', 5:'MEM_RES'}
RA  = {0x703C07:'SYS_MEM_CAP', 0x400:'UNCACHEABLE', 0x2:'INITIALIZED'}
MT  = {0:'Reserv', 4:'BsData', 6:'RtData', 7:'Conv', 0xB:'MmIO'}
CA  = {0x02:'WRITE_BACK', 0x22:'WRITE_BACK_XN', 0x20:'WRITE_THROUGH_XN', 0x23:'WRITE_THROUGH_XN',
       0x25:'UNCACHED_UNBUFFERED_XN', 0x00:'NS_DEVICE'}

memorymap = dt.get_node("/soc/memorymap")
for node in memorymap.nodes:

    p = {prop.name: prop.data for prop in node.props
             if hasattr(prop, "data")}
    name = p["MemLabel"][0]
    address = p["reg"][0] << 32 | p["reg"][1]
    length = p["reg"][2] << 32 | p["reg"][3]
    hob = HOB[p["BuildHob"][0]]
    res=RT[p["ResourceType"][0]]
    resa = RA[p["ResourceAttribute"][0]]
    mem = MT[p["MemoryType"][0]]
    ca = CA[p["CacheAttributes"][0]]



    print(f'{{"{name}", 0x{address:08X}, 0x{length:08X}, {hob}, {res}, {resa}, {mem}, {ca}}},')
