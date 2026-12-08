import os
import re
import html
import heapq
from xml.sax.saxutils import escape
from PIL import Image, ImageDraw, ImageFont

BASE = r"D:\Users\Lenovo\.gemini\Ai system Anaylist Intern"
BLUEPRINT = os.path.join(BASE, "workflow_blueprint.md")
OUT = os.path.join(BASE, "output")
os.makedirs(OUT, exist_ok=True)

LANES = [
    ("L1", "Customer", "#DAE8FC", "#6C8EBF"),
    ("L2", "Food Delivery Mobile App", "#D5E8D4", "#82B366"),
    ("L3", "Backend / Order Management System", "#E1D5E7", "#9673A6"),
    ("L4", "Payment Gateway", "#FFF2CC", "#D6B656"),
    ("L5", "Restaurant / Restaurant Manager", "#FFE6CC", "#D79B00"),
    ("L6", "Kitchen Staff", "#F8CECC", "#B85450"),
    ("L7", "Delivery Management System", "#B1DDF0", "#10739E"),
    ("L8", "Delivery Partner", "#E6E6E6", "#666666"),
]
LANE_INDEX = {code: i for i, (code, *_ ) in enumerate(LANES)}
LANE_NAMES = {code: name for code, name, *_ in LANES}

text = open(BLUEPRINT, "r", encoding="utf-8").read()
master_start = text.index("Master Flow Table")
master_end = text.index("5. Decision and Exception Paths")
master_block = text[master_start:master_end]

rows = {}
for line in master_block.splitlines():
    if "\t" in line:
        cells = [c.strip() for c in line.split("\t")]
    elif line.startswith("|"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
    else:
        continue
    if len(cells) < 7:
        continue
    step_match = re.match(r"(START|S\d{2}|D\d{2}|E\d{2})(?:\s+[HA])?$", cells[0])
    if not step_match:
        continue
    step = step_match.group(1)
    pos = cells[1]
    m = re.match(r"(L\d)([AB])·C(\d{2})", pos)
    if not m:
        continue
    rows[step] = {
        "lane": m.group(1),
        "row": m.group(2),
        "col": int(m.group(3)),
        "process": cells[2],
        "next": cells[5],
        "handoff": cells[6],
    }

human = set()
for lane_code in ("L1", "L5", "L6", "L8"):
    for sid, r in rows.items():
        if r["lane"] == lane_code and sid not in ("START",) and not sid.startswith("D") and not sid.startswith("E"):
            human.add(sid)

pages = [
    ("Order and Payment", 1, 24, lambda c: c >= 1 and c <= 24,
     set(["START"] + [s for s in rows if s.startswith("S") and 1 <= rows[s]["col"] <= 22] +
         [s for s in rows if s.startswith("D") and 1 <= rows[s]["col"] <= 21] +
         ["E01", "E02"])),
]

page2_ids = set(["S23","S24","D06","S25","S26","S27","E03","S28","S29","S30","S31","S32","D07","S33","S34","S35","S36","D08","S37","D09","S38","S39","S40","D10","S41","S42","S43"])
page3_ids = set([s for s in rows if s.startswith("S") and rows[s]["col"] >= 33] +
                [s for s in rows if s.startswith("D") and rows[s]["col"] >= 42] +
                ["E04","E05"])

PAGES = [
    ("Order and Payment", 1, 24, set(["START","E01","E02","D01","D02","D03","D04","D05"] +
                                       [f"S{i:02d}" for i in range(1,23)])),
    ("Confirmation, Kitchen, Dispatch", 2, 12, page2_ids),
    ("Pickup, Delivery, Closure", 3, 18, page3_ids),
]

def col_for(page_num, global_col):
    if page_num == 1:
        return global_col
    if page_num == 2:
        return global_col - 22
    return global_col - 32

def extract_targets(next_text):
    return re.findall(r"S\d{2}|E\d{2}", next_text)

def decision_labels(step, next_text):
    labels = {}
    yes = re.search(r"YES[^\n]*?[→>]\s*(S\d{2}|E\d{2})", next_text)
    no = re.search(r"NO[^\n]*?[→>]\s*(S\d{2}|E\d{2})", next_text)
    if yes:
        labels[yes.group(1)] = "YES"
    if no:
        labels[no.group(1)] = "NO"
    return labels

def handoff_for(step, target):
    raw = rows[step]["handoff"]
    ids = re.findall(r"H\d{2}", raw)
    if not ids:
        return None
    if len(ids) == 1:
        return ids[0]
    patterns = re.findall(r"(H\d{2})[^;]*?→S\d{2}", raw)
    for hid in patterns:
        if target.startswith("S") and target in raw:
            pass
    for hid in ids:
        pos = raw.find(hid)
        tail = raw[pos:]
        arrow = re.search(r"→(S\d{2}|E\d{2})", tail)
        if arrow and arrow.group(1) == target:
            return hid
    return ids[0]

def handoff_text(hid):
    start = text.find(hid + "\t")
    if start < 0:
        m = re.search(rf"^{hid}\s+(.+)$", text, re.M)
        return m.group(1).split("\t")[0].strip() if m else hid
    line = text[start:text.find("\n", start)].strip()
    parts = line.split("\t")
    return hid if len(parts) < 3 else hid

def label_for_handoff(hid):
    m = re.search(rf"^{hid}\s+([^\n]+)$", text, re.M)
    if m:
        return hid
    return hid

font_reg = r"C:\Windows\Fonts\arial.ttf"
font_bold = r"C:\Windows\Fonts\arialbd.ttf"
font_italic = r"C:\Windows\Fonts\ariali.ttf"

def pil_font(size, bold=False, italic=False):
    path = font_bold if bold else (font_italic if italic else font_reg)
    return ImageFont.truetype(path, size)

def draw_wrapped(draw, xy, text_value, font, fill, max_width, line_spacing=2, bold_prefix=False):
    x, y = xy
    if bold_prefix and "\n" in text_value:
        first, rest = text_value.split("\n", 1)
        draw.text((x, y), first, font=pil_font(font.size, bold=True), fill=fill)
        y += font.size + line_spacing
        text_value = rest
    words = text_value.split()
    line = ""
    for word in words:
        test = (line + " " + word).strip()
        if draw.textbbox((0, 0), test, font=font)[2] > max_width:
            draw.text((x, y), line, font=font, fill=fill)
            y += font.size + line_spacing
            line = word
        else:
            line = test
    if line:
        draw.text((x, y), line, font=font, fill=fill)
    return y

def box_xy(page_num, r):
    col = col_for(page_num, r["col"])
    lane_i = LANE_INDEX[r["lane"]]
    lane_top = 90 + lane_i * 170
    cx = 120 + 130 * (col - 1) + 65
    cy = lane_top + (55 if r["row"] == "A" else 120)
    return cx, cy

def edge_route(draw, p1, p2, color, dashed=False, dotted=False, width=2, label=None):
    x1, y1 = p1
    x2, y2 = p2
    midx = (x1 + x2) // 2
    if abs(x2 - x1) >= abs(y2 - y1):
        points = [(x1,y1),(midx,y1),(midx,y2),(x2,y2)]
    else:
        midy = (y1 + y2) // 2
        points = [(x1,y1),(x1,midy),(x2,midy),(x2,y2)]
    if dashed:
        dash_len = 10
        for a, b in zip(points, points[1:]):
            length = int(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5)
            if length == 0:
                continue
            nx, ny = (b[0]-a[0])/length, (b[1]-a[1])/length
            d = 0
            while d < length:
                sx=a[0]+nx*d; sy=a[1]+ny*d
                d2=min(d+dash_len,length)
                ex=a[0]+nx*d2; ey=a[1]+ny*d2
                draw.line((int(sx),int(sy),int(ex),int(ey)),fill=color,width=width)
                d += dash_len*2
    elif dotted:
        for a,b in zip(points,points[1:]):
            length=int(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5)
            if length == 0:
                continue
            nx,ny=(b[0]-a[0])/length,(b[1]-a[1])/length
            d=0
            while d<length:
                sx=a[0]+nx*d; sy=a[1]+ny*d
                draw.ellipse((int(sx-2),int(sy-2),int(sx+2),int(sy+2)),fill=color)
                d+=7
    else:
        for a,b in zip(points,points[1:]):
            draw.line((a[0],a[1],b[0],b[1]),fill=color,width=width)
    # arrow head at target
    a=points[-2]; b=points[-1]
    dx,dy=b[0]-a[0],b[1]-a[1]
    if dx==0 and dy==0:
        dx,dy=1,0
    length=(dx*dx+dy*dy)**0.5
    ux,uy=dx/length,dy/length
    px,py=-uy,ux
    size=10
    tip=(b[0],b[1])
    left=(b[0]-ux*size+px*size*.55,b[1]-uy*size+py*size*.55)
    right=(b[0]-ux*size-px*size*.55,b[1]-uy*size-py*size*.55)
    draw.polygon([tip,left,right],fill=color)
    if label:
        lx=(p1[0]+p2[0])//2
        ly=(p1[1]+p2[1])//2
        f=pil_font(9,italic=True)
        bbox=draw.textbbox((0,0),label,font=f)
        w=bbox[2]-bbox[0]+8; h=bbox[3]-bbox[1]+4
        draw.rounded_rectangle((lx-w//2,ly-h//2,lx+w//2,ly+h//2),radius=3,fill="white",outline="#FFFFFF")
        draw.text((lx-w//2+4,ly-h//2+1),label,font=f,fill="#333333")

def make_pil_page(page_title, page_num, col_count, ids):
    scale=2
    W=120+130*col_count+40
    H=90+8*170+40
    im=Image.new("RGB",(W*scale,H*scale),"white")
    d=ImageDraw.Draw(im)
    def sc(v): return v*scale

    d.rectangle((sc(0),sc(0),sc(W),sc(H)),fill="white")
    d.text((sc(130),sc(18)),page_title,font=pil_font(18*0+16,bold=True),fill="#1F3864")
    d.text((sc(130),sc(48)),f"Online Food Ordering and Delivery  |  Page {page_num} of 3  |  Version 1.0  |  Author: Business Analysis  |  Date: 2026-12-08",
           font=pil_font(9),fill="#333333")

    for i,(code,name,fill,stroke) in enumerate(LANES):
        y=90+i*170
        d.rectangle((sc(120),sc(y),sc(W-20),sc(y+170)),fill="#FAFAFA",outline="#BFBFBF",width=sc(1))
        d.rectangle((sc(0),sc(y),sc(120),sc(y+170)),fill=fill,outline=stroke,width=sc(2))
        d.text((sc(12),sc(y+8)),name,font=pil_font(9,bold=True),fill="#1F1F1F")
        d.text((sc(12),sc(y+62)),"A",font=pil_font(10,bold=True),fill="#555555")
        d.text((sc(12),sc(y+127)),"B",font=pil_font(10,bold=True),fill="#555555")

    # boxes
    for sid in ids:
        r=rows[sid]
        cx,cy=box_xy(page_num,r)
        lane_i=LANE_INDEX[r["lane"]]
        _,_,fill,stroke=LANES[lane_i]
        cx*=scale; cy*=scale
        if sid.startswith("D"):
            w,h=120*scale,80*scale
            pts=[(cx,cy-h//2),(cx+w//2,cy),(cx,cy+h//2),(cx-w//2,cy)]
            d.polygon(pts,fill="white",outline="#1F3864")
            # Pillow polygon outline width unsupported on version, redraw edges
            for a,b in zip(pts,pts[1:]+pts[:1]):
                d.line((a[0],a[1],b[0],b[1]),fill="#1F3864",width=sc(2))
        elif sid.startswith(("E","START")):
            w,h=(100*scale,40*scale) if sid.startswith("START") or sid.startswith("E") else (120*scale,56*scale)
            if sid.startswith("E"):
                d.rounded_rectangle((cx-w//2,cy-h//2,cx+w//2,cy+h//2),radius=sc(18),fill="#F4CCCC",outline="#C00000",width=sc(3))
            elif sid=="START":
                d.ellipse((cx-w//2,cy-h//2,cx+w//2,cy+h//2),fill="#D5E8D4",outline="#82B366",width=sc(2))
        else:
            w,h=120*scale,56*scale
            border="#B85450" if r["row"]=="B" else stroke
            if sid in human:
                d.rounded_rectangle((cx-w//2,cy-h//2,cx+w//2,cy+h//2),radius=sc(8),fill=fill,outline=border,width=sc(2))
            else:
                d.rectangle((cx-w//2,cy-h//2,cx+w//2,cy+h//2),fill=fill,outline=border,width=sc(2))
        # text
        process=r["process"]
        box_w=(120 if not sid.startswith(("D","E","START")) else (120 if sid.startswith("D") else 100))*scale
        f1=pil_font(10,bold=True)
        f2=pil_font(9)
        first=f"{sid}"
        rest=process
        maxw=box_w-sc(12)
        bbox=d.textbbox((0,0),first,font=f1)
        tx=cx-(bbox[2]-bbox[0])//2
        ty=cy-h//2+sc(6)
        d.text((tx,ty),first,font=f1,fill="#111111")
        ty+=sc(14)
        words=rest.split()
        line=""
        lines=[]
        for word in words:
            test=(line+" "+word).strip()
            if d.textbbox((0,0),test,font=f2)[2]>maxw:
                lines.append(line); line=word
            else:
                line=test
        if line: lines.append(line)
        line_h=sc(10)
        start_y=ty
        if len(lines)>4:
            lines=lines[:4]
        total=len(lines)*line_h
        start_y=cy-total//2+sc(8)
        for line in lines:
            bbox=d.textbbox((0,0),line,font=f2)
            d.text((cx-(bbox[2]-bbox[0])//2,start_y),line,font=f2,fill="#111111")
            start_y+=line_h

    # edge centers: edge from box boundary
    def center(sid):
        cx,cy=box_xy(page_num,rows[sid])
        return cx*scale,cy*scale

    def process_edge(source,target):
        if source not in ids or target not in ids:
            return
        sx,sy=center(source); tx,ty=center(target)
        sw,sh=(120*scale,80*scale) if source.startswith("D") else ((100*scale,40*scale) if source.startswith(("START","E")) else (120*scale,56*scale))
        tw,th=(120*scale,80*scale) if target.startswith("D") else ((100*scale,40*scale) if target.startswith(("START","E")) else (120*scale,56*scale))
        if tx>=sx:
            p1=(sx+sw//2,sy)
            p2=(tx-tw//2,ty)
        elif ty!=sy:
            p1=(sx,sy+sh//2)
            p2=(tx,ty-th//2)
        else:
            p1=(sx-sw//2,sy)
            p2=(tx+tw//2,ty)
        dashed=rows[source]["row"]=="B" or rows[target]["row"]=="B"
        dotted=((source=="S23" and target=="S30") or (source=="S52" and target=="S50") or (source=="S59" and target=="S58"))
        cross_lane=rows[source]["lane"]!=rows[target]["lane"]
        hid=None
        if cross_lane:
            hid=handoff_for(source,target)
        label=f"{hid}" if hid else None
        edge_route(d,p1,p2,(0x66,0x66,0x66) if dotted else (0xB8,0x54,0x50) if dashed else (0x33,0x33,0x33),
                   dashed=dashed,dotted=dotted,width=sc(2),label=label)

    offpage_skips={("S22","S23"),("S22","S24"),("S41","S44"),("S36","S46"),("S43","S50")}
    for source,r in rows.items():
        if source not in ids:
            continue
        for target in extract_targets(r["next"]):
            if (source,target) in offpage_skips:
                continue
            process_edge(source,target)
    # special dotted edges
    if "S23" in ids and "S30" in ids: process_edge("S23","S30")
    if "S52" in ids and "S50" in ids: process_edge("S52","S50")
    if "S59" in ids and "S58" in ids: process_edge("S59","S58")

    # off-page circles
    def offpage(letter,cx,cy):
        cx*=scale; cy*=scale
        d.ellipse((cx-sc(14),cy-sc(14),cx+sc(14),cy+sc(14)),fill="white",outline="#1F3864",width=sc(2))
        bbox=d.textbbox((0,0),letter,font=pil_font(11,bold=True))
        d.text((cx-(bbox[2]-bbox[0])//2,cy-(bbox[3]-bbox[1])//2-sc(1)),letter,font=pil_font(11,bold=True),fill="#1F3864")

    if page_num==1:
        cy=90+LANE_INDEX["L3"]*170+55
        offpage("A",W-42,cy)
    if page_num==2:
        offpage("A",box_xy(2,rows["S23"])[0]+75,box_xy(2,rows["S23"])[1]-35)
        offpage("B",W-42,90+LANE_INDEX["L7"]*170+55)
        offpage("C",W-42,90+LANE_INDEX["L6"]*170+55)
        offpage("D",W-42,90+LANE_INDEX["L2"]*170+55)
    if page_num==3:
        offpage("B",box_xy(3,rows["S44"])[0]-75,box_xy(3,rows["S44"])[1]-35)
        offpage("C",box_xy(3,rows["S46"])[0]-75,box_xy(3,rows["S46"])[1]-35)
        offpage("D",box_xy(3,rows["S50"])[0]-75,box_xy(3,rows["S50"])[1]-35)

    if page_num==1:
        lx=W-300; ly=90+8*170-150
        d.rounded_rectangle((sc(lx),sc(ly),sc(W-30),sc(H-20)),radius=sc(8),fill="white",outline="#1F3864",width=sc(2))
        d.text((sc(lx+12),sc(ly+10)), "Legend",font=pil_font(11,bold=True),fill="#1F3864")
        d.rounded_rectangle((sc(lx+12),sc(ly+38),sc(lx+132),sc(ly+94)),radius=sc(8),fill="#DAE8FC",outline="#6C8EBF",width=sc(1))
        d.text((sc(lx+18),sc(ly+48)), "Human action",font=pil_font(9),fill="#111111")
        d.rectangle((sc(lx+150),sc(ly+38),sc(lx+270),sc(ly+94)),fill="#DAE8FC",outline="#6C8EBF",width=sc(1))
        d.text((sc(lx+156),sc(ly+48)), "Automated",font=pil_font(9),fill="#111111")

    return im


def xml_vertex(cell_id, value, x, y, w, h, style):
    escaped_value=escape(value, {'"':"&quot;","'":"&apos;"})
    return f'<mxCell id="{escape(cell_id)}" value="{escaped_value}" style="{escape(style)}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>'


def make_drawio():
    mxfile = ['<mxfile host="app.diagrams.net" modified="2026-12-08T12:14:48.704Z" agent="GitHub Copilot" version="24.7.17" type="device">']
    for title, page_num, col_count, ids in PAGES:
        W = 120 + 130 * col_count + 40
        H = 90 + 8 * 170 + 40
        mxfile.append(f'<diagram id="page{page_num}" name="{escape(title)}">')
        mxfile.append(f'<mxGraphModel dx="1600" dy="900" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{W}" pageHeight="{H}" math="0" shadow="0"><root>')
        mxfile.append('<mxCell id="0"/><mxCell id="1" parent="0"/>')

        mxfile.append(xml_vertex(f"title{page_num}", escape(f"Online Food Ordering and Delivery — {title}"), 130, 12, W-260, 30,
                                 "text;html=1;align=left;verticalAlign=middle;fontFamily=Arial;fontSize=16;fontStyle=1;fontColor=#1F3864;strokeColor=none;fillColor=none"))
        mxfile.append(xml_vertex(f"meta{page_num}", escape("Version 1.0  |  Author: Business Analysis  |  Date: 2026-12-08"), 130, 48, W-260, 20,
                                 "text;html=1;align=left;verticalAlign=middle;fontFamily=Arial;fontSize=9;fontColor=#333333;strokeColor=none;fillColor=none"))

        for i,(code,name,fill,stroke) in enumerate(LANES):
            y=90+i*170
            mxfile.append(xml_vertex(f"lane{page_num}_{code}", escape(name), 0, y, 120, 170,
                                     f"rounded=0;whiteSpace=wrap;html=1;fontFamily=Arial;fontSize=9;fontStyle=1;align=center;verticalAlign=middle;fillColor={fill};strokeColor={stroke};strokeWidth=2"))
            mxfile.append(xml_vertex(f"lane_bg{page_num}_{code}", "", 120, y, W-140, 170,
                                     "rounded=0;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#BFBFBF;strokeWidth=1"))
            mxfile.append(xml_vertex(f"rowA{page_num}_{code}", "A", 96, y+25, 20, 20,
                                     "text;html=1;align=center;verticalAlign=middle;fontFamily=Arial;fontSize=10;fontStyle=1;strokeColor=none;fillColor=none"))
            mxfile.append(xml_vertex(f"rowB{page_num}_{code}", "B", 96, y+90, 20, 20,
                                     "text;html=1;align=center;verticalAlign=middle;fontFamily=Arial;fontSize=10;fontStyle=1;strokeColor=none;fillColor=none"))

        for sid in ids:
            r=rows[sid]
            cx,cy=box_xy(page_num,r)
            lane_i=LANE_INDEX[r["lane"]]
            _,_,fill,stroke=LANES[lane_i]
            x=cx-60; y=cy-28
            value=f"<b>{sid}</b><br/>"+html.escape(r["process"])
            if sid.startswith("D"):
                w,h=120,80
                x=cx-w//2; y=cy-h//2
                style="shape=mxgraph.basic.diamond;html=1;whiteSpace=wrap;fillColor=#FFFFFF;strokeColor=#1F3864;strokeWidth=2;fontFamily=Arial;fontSize=9;"
            elif sid.startswith("E"):
                w,h=100,40
                x=cx-w//2; y=cy-h//2
                style="shape=mxgraph.basic.terminator;html=1;whiteSpace=wrap;fillColor=#F4CCCC;strokeColor=#C00000;strokeWidth=3;fontFamily=Arial;fontSize=9;"
            elif sid=="START":
                w,h=100,40
                x=cx-w//2; y=cy-h//2
                style="ellipse;html=1;whiteSpace=wrap;fillColor=#D5E8D4;strokeColor=#82B366;strokeWidth=2;fontFamily=Arial;fontSize=9;"
            else:
                w,h=120,56
                x=cx-w//2; y=cy-h//2
                border="#B85450" if r["row"]=="B" else stroke
                if r["row"]=="B":
                    border_style=";dashed=1;dashPattern=8 4"
                else:
                    border_style=""
                if sid in human:
                    style=f"rounded=1;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={border};strokeWidth=2;fontFamily=Arial;fontSize=9;arcSize=12"+border_style
                else:
                    style=f"rounded=0;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={border};strokeWidth=2;fontFamily=Arial;fontSize=9"+border_style
            mxfile.append(xml_vertex(sid, value, x, y, w, h, style))

        offpage_skips={("S22","S23"),("S22","S24"),("S41","S44"),("S36","S46"),("S43","S50")}
        edge_seq=1
        def add_edge(source,target,style_extra="",label=None):
            nonlocal edge_seq
            sid=f"edge{page_num}_{edge_seq}"
            edge_seq+=1
            label_value=escape(label) if label else ""
            style="edgeStyle=orthogonalEdgeStyle;rounded=1;jettySize=auto;orthogonalLoop=1;html=1;endArrow=block;endFill=1;strokeWidth=2;fontFamily=Arial;fontSize=9;"+style_extra
            mxfile.append(f'<mxCell id="{sid}" value="{label_value}" style="{escape(style)}" edge="1" parent="1" source="{escape(source)}" target="{escape(target)}"><mxGeometry relative="1" as="geometry"><mxPoint x="0" y="0" as="sourcePoint"/><mxPoint x="0" y="0" as="targetPoint"/></mxGeometry></mxCell>')

        for source,r in rows.items():
            if source not in ids:
                continue
            labels=decision_labels(source,r["next"]) if source.startswith("D") else {}
            for target in extract_targets(r["next"]):
                if (source,target) in offpage_skips:
                    continue
                if target not in ids:
                    continue
                dotted=((source=="S23" and target=="S30") or (source=="S52" and target=="S50") or (source=="S59" and target=="S58"))
                exception=r["row"]=="B" or rows[target]["row"]=="B"
                if dotted:
                    extra="dashed=1;dashPattern=1 5;strokeColor=#666666;"
                elif exception:
                    extra="dashed=1;dashPattern=8 4;strokeColor=#B85450;"
                else:
                    extra="strokeColor=#333333;"
                cross_lane=r["lane"]!=rows[target]["lane"]
                hid=handoff_for(source,target) if cross_lane else None
                label=hid if hid else None
                if source.startswith("D") and target in labels:
                    label=f"{labels[target]} {label}" if label else labels[target]
                add_edge(source,target,extra,label)

        # Off-page connector circles and page-entry connections
        def off_circle(letter,cx,cy,cid):
            mxfile.append(xml_vertex(cid, letter, cx-14, cy-14, 28, 28,
                                     "ellipse;html=1;whiteSpace=wrap;fillColor=#FFFFFF;strokeColor=#1F3864;strokeWidth=2;fontFamily=Arial;fontSize=11;fontStyle=1"))
        if page_num==1:
            cy=90+LANE_INDEX["L3"]*170+55
            off_circle("A",W-42,cy,"offA_exit")
        if page_num==2:
            s23x,s23y=box_xy(2,rows["S23"])
            off_circle("A",s23x-75,s23y-35,"offA_entry")
            off_circle("B",W-42,90+LANE_INDEX["L7"]*170+55,"offB_exit")
            off_circle("C",W-42,90+LANE_INDEX["L6"]*170+55,"offC_exit")
            off_circle("D",W-42,90+LANE_INDEX["L2"]*170+55,"offD_exit")
            add_edge("offA_entry","S23","","H28")
            add_edge("offA_entry","S24","","H29")
        if page_num==3:
            s44x,s44y=box_xy(3,rows["S44"])
            s46x,s46y=box_xy(3,rows["S46"])
            s50x,s50y=box_xy(3,rows["S50"])
            off_circle("B",s44x-75,s44y-35,"offB_entry")
            off_circle("C",s46x-75,s46y-35,"offC_entry")
            off_circle("D",s50x-75,s50y-35,"offD_entry")
            add_edge("offB_entry","S44","","H47")
            add_edge("offC_entry","S46","","H41")
            add_edge("offD_entry","S50","")

        if page_num==1:
            lx=W-310; ly=90+8*170-200
            mxfile.append(xml_vertex("legend","Legend",lx,ly,280,150,
                                     "rounded=1;html=1;whiteSpace=wrap;align=left;verticalAlign=top;spacingLeft=10;spacingTop=8;fillColor=#FFFFFF;strokeColor=#1F3864;fontFamily=Arial;fontSize=11;fontStyle=1"))

        mxfile.append('</root></mxGraphModel></diagram>')
    mxfile.append('</mxfile>')
    path=os.path.join(OUT,"online_food_ordering_workflow.drawio")
    open(path,"w",encoding="utf-8").write("\n".join(mxfile))
    return path


def save_exports():
    images=[]
    for title,page_num,col_count,ids in PAGES:
        im=make_pil_page(title,page_num,col_count,ids)
        png=os.path.join(OUT,f"page{page_num}.png")
        im.save(png,dpi=(300,300))
        images.append(im.convert("RGB"))
    pdf=os.path.join(OUT,"online_food_ordering_workflow.pdf")
    images[0].save(pdf,save_all=True,append_images=images[1:],resolution=300.0)
    return pdf


import fitz
import shutil
import tempfile
import xml.etree.ElementTree as ET

PAGE_GROUPS = [
    ("Order and Payment", 1, 24,
     {"START", "E01", "E02", "D01", "D02", "D03", "D04", "D05"} |
     {f"S{i:02d}" for i in range(1, 23)}),
    ("Confirmation, Kitchen, Dispatch", 2, 12,
     {"S23","S24","D06","S25","S26","S27","E03","S28","S29","S30",
      "S31","S32","D07","S33","S34","S35","S36","D08","S37","D09","S38",
      "S39","S40","D10","S41","S42","S43"}),
    ("Pickup, Delivery, Closure", 3, 18,
     {f"S{i:02d}" for i in range(44, 65)} | {"D11","D12","E04","E05"}),
]

# The source blueprint is column-based. Keep those positions while widening the
# slots enough for readable labels; the PDF and Draw.io use the same geometry.
PITCH = 232
NODE_W = 220
NODE_H = 132
DIAMOND_W = 244
DIAMOND_H = 160
LANE_H = 276
LEFT = 250
COL_START = LEFT + 110
TOP = 116
SCALE_PT = 0.75
ROW_Y = {"A": 68, "B": 208}
TITLE = "Online Food Ordering and Delivery"
DATE = "2026-12-08"
FONT_SIZE_PX = 17
FONT_SIZE_PT = 12.5

def local_column(page_num, global_col):
    return global_col if page_num == 1 else global_col - (22 if page_num == 2 else 32)

def node_center(page_num, step):
    r = rows[step]
    col = local_column(page_num, r["col"])
    row_y = ROW_Y[r["row"]]
    if step.startswith("D"):
        row_y += 12 if r["row"] == "A" else -12
    return (COL_START + (col - 1) * PITCH + PITCH / 2,
            TOP + LANE_INDEX[r["lane"]] * LANE_H + row_y)

def node_size(step):
    if step.startswith("D"):
        return DIAMOND_W, DIAMOND_H
    if step.startswith(("START", "E")):
        return 210, 100
    font=fitz.Font(fontfile=font_reg)
    max_width=(NODE_W-24)*SCALE_PT
    lines=1
    current=""
    for word in rows[step]["process"].split():
        candidate=(current+" "+word).strip()
        if current and font.text_length(candidate,fontsize=FONT_SIZE_PT)>max_width:
            lines+=1
            current=word
        else:
            current=candidate
    height=min(NODE_H,max(78,38+18*lines))
    return NODE_W,height

def decision_lines(step):
    question=rows[step]["process"]
    regular=fitz.Font(fontfile=font_reg)
    bold=fitz.Font(fontfile=font_bold)
    line_height=14.5
    half_width=DIAMOND_W*SCALE_PT/2
    half_height=DIAMOND_H*SCALE_PT/2
    padding=8.5

    def line_limit(count,index,size):
        offset=(index-(count-1)/2)*line_height
        glyph_extent=abs(offset)+size/2
        return max(0,2*half_width*(1-glyph_extent/half_height)-2*padding)

    words=question.split()
    for body_count in range(1,6):
        total=body_count+1
        if bold.text_length(step,fontsize=13.0)>line_limit(total,0,13.0):
            continue
        limits=[line_limit(total,i+1,12.5) for i in range(body_count)]
        target_width=sum(regular.text_length(w,fontsize=12.5) for w in words)
        target_width+=(len(words)-1)*regular.text_length(" ",fontsize=12.5)
        target_width/=body_count

        def partition(word_index,line_index):
            if line_index==body_count:
                return ([],0) if word_index==len(words) else None
            remaining=body_count-line_index-1
            best=None
            for end in range(word_index+1,len(words)-remaining+1):
                line=" ".join(words[word_index:end])
                width=regular.text_length(line,fontsize=12.5)
                if width>limits[line_index]:
                    continue
                tail=partition(end,line_index+1)
                if tail is None:
                    continue
                score=(width-target_width)**2+tail[1]
                candidate=([line]+tail[0],score)
                if best is None or score<best[1]:
                    best=candidate
            return best

        wrapped=partition(0,0)
        if wrapped:
            return [step]+wrapped[0]
    raise RuntimeError(f"Decision text cannot fit inside its diamond: {step}")

def page_size(col_count):
    return (COL_START + (col_count - 1) * PITCH + NODE_W + 90,
            TOP + len(LANES) * LANE_H + 72)

def _port_entry_points(page_num,letter,target,cols):
    port=_page_port(page_num,letter,cols,False)
    tx,ty=node_center(page_num,target)
    left=tx-node_size(target)[0]/2
    track=left-12
    return [(port[0]+14,port[1]),(track,port[1]),(track,ty),(left,ty)]

def _port_exit_points(page_num,source,letter,cols):
    sx,sy=node_center(page_num,source)
    port=_page_port(page_num,letter,cols,True)
    right=sx+node_size(source)[0]/2
    if abs(sy-port[1])<1:
        return [(right,sy),(port[0]-14,port[1])]
    lane_top=TOP+LANE_INDEX[rows[source]["lane"]]*LANE_H
    track=lane_top+LANE_H/2
    source_edge=sy+node_size(source)[1]/2 if rows[source]["row"]=="A" else sy-node_size(source)[1]/2
    return [(sx,source_edge),(sx,track),(port[0]-14,track),(port[0]-14,port[1])]

def _handoff_ids_for(source, target):
    raw = rows[source]["handoff"]
    all_ids = re.findall(r"H\d{2}", raw)
    special = {
        ("S06", "S07"): ["H06", "H07"],
        ("S10", "S11"): ["H11", "H12"],
        ("S15", "S16"): ["H17", "H18"],
        ("S38", "S26"): ["H31"],
        ("S38", "S27"): ["H32"],
        ("S59", "S58"): ["H63"],
        ("S26", "E03"): ["H31"],
        ("S27", "E03"): ["H33"],
        ("D05", "S15"): ["H25"],
        ("S21", "E02"): ["H27"],
        ("S64", "E05"): ["H69"],
    }
    if (source, target) in special:
        return special[(source, target)]
    if not all_ids:
        return []
    explicit = []
    for hid in all_ids:
        after = raw[raw.find(hid) + len(hid):]
        match = re.search(r"→\s*(S\d{2}|E\d{2})", after)
        if match and match.group(1) == target:
            explicit.append(hid)
    if explicit:
        return explicit
    branch = decision_labels(source, rows[source]["next"]) if source.startswith("D") else {}
    if target in branch:
        needle = branch[target]
        match = re.search(rf"{needle}\s*:\s*(H\d{{2}})", raw)
        if match:
            return [match.group(1)]
    return all_ids[:1]

def _handoff_label(source, target):
    ids = _handoff_ids_for(source, target)
    return " / ".join(ids)

def _is_dotted(source, target):
    return (source, target) in {
        ("S23", "S30"), ("S52", "S50"), ("S59", "S58")
    }

def _is_exception(source, target):
    return rows[source]["row"] == "B" or rows[target]["row"] == "B"

OFFPAGE_OUT = {
    1: {("S22","S23"):("A","H28"), ("S22","S24"):("A","H29")},
    2: {("S41","S44"):("B","H47"), ("S36","S46"):("C","H41"),
        ("S43","S50"):("D","")},
}
OFFPAGE_IN = {
    2: {"A": [("S23","H28"),("S24","H29")]},
    3: {"B": [("S44","H47")], "C": [("S46","H41")], "D": [("S50","")]},
}

def _visible_edge_label(source, target, branch_labels):
    parts = []
    if source.startswith("D") and target in branch_labels:
        parts.append(branch_labels[target])
    if rows[source]["lane"] != rows[target]["lane"]:
        h = _handoff_label(source, target)
        if h:
            parts.append(h)
    return " · ".join(parts)

def _branch_label_center(page_num,source,target):
    sx,sy=node_center(page_num,source)
    tx,ty=node_center(page_num,target)
    branch=decision_labels(source,rows[source]["next"]).get(target)
    direction=1 if tx>sx else (-1 if tx<sx else (-1 if branch=="YES" else 1))
    vertical=-45 if branch=="YES" else 45
    return sx+direction*90,sy+vertical

def _branch_label_width(label):
    font=ImageFont.truetype(font_italic,12)
    return max(28,round(font.getlength(label)+10))

def _edge_label_center(page_num,source,target,label,points,ids):
    if source.startswith("D") and target in decision_labels(source,rows[source]["next"]):
        return _branch_label_center(page_num,source,target)
    width=_branch_label_width(label)
    obstacles=_route_obstacles(page_num,ids,source,target)
    segments=[]
    traveled=0
    for (x1,y1),(x2,y2) in zip(points,points[1:]):
        length=abs(x2-x1)+abs(y2-y1)
        segments.append((traveled+length/2,length,(x1,y1),(x2,y2)))
        traveled+=length
    segments.sort(key=lambda item:(item[0]>180,item[0],-item[1]))
    for _,length,(x1,y1),(x2,y2) in segments:
        if length<12:
            continue
        if abs(y2-y1)<1e-7:
            candidates=[((x1+x2)/2,y1-16),((x1+x2)/2,y1+16)]
        else:
            candidates=[(x1-width/2-8,(y1+y2)/2),(x1+width/2+8,(y1+y2)/2)]
        for cx,cy in candidates:
            label_rect=(cx-width/2,cy-9,cx+width/2,cy+9)
            if any(label_rect[0]<ox+hw+2 and label_rect[2]>ox-hw-2 and
                   label_rect[1]<oy+hh+2 and label_rect[3]>oy-hh-2
                   for _,ox,oy,hw,hh,_ in obstacles):
                continue
            return cx,cy
    _,_,(x1,y1),(x2,y2)=max(segments,key=lambda item:item[1])
    return ((x1+x2)/2,(y1+y2)/2-18) if abs(y2-y1)<1e-7 else (x1+width/2+8,(y1+y2)/2)

def _edge_specs(page_num, ids):
    specs = []
    skipped = set(OFFPAGE_OUT.get(page_num, {}).keys())
    for source in rows:
        if source not in ids:
            continue
        branch_labels = decision_labels(source, rows[source]["next"]) if source.startswith("D") else {}
        for target in extract_targets(rows[source]["next"]):
            if target not in ids or (source, target) in skipped:
                continue
            specs.append((source, target, _visible_edge_label(source, target, branch_labels),
                          _is_exception(source, target), _is_dotted(source, target)))
    for source, target in (("S23","S30"),("S52","S50"),("S59","S58")):
        if source in ids and target in ids and not any(a==source and b==target for a,b,*_ in specs):
            specs.append((source,target,_visible_edge_label(source,target,{}),False,True))
    for letter, entries in OFFPAGE_IN.get(page_num, {}).items():
        for target, label in entries:
            specs.append((f"PORT_{letter}", target, label, False, False))
    return specs

ROUTE_CLEARANCE = 6
ROUTE_LEAD = 4
ROUTE_BEND_COST = 24
_ROUTE_CACHE = {}

def _route_obstacles(page_num,ids,source,target):
    obstacles=[]
    for sid in ids:
        cx,cy=node_center(page_num,sid)
        width,height=node_size(sid)
        padding=0 if sid in (source,target) else ROUTE_CLEARANCE
        obstacles.append((sid,cx,cy,width/2+padding,height/2+padding,
                          sid.startswith("D")))
    return obstacles

def _segment_blocked(first,last,obstacles):
    x1,y1=first
    x2,y2=last
    if abs(y2-y1)<1e-7:
        low,high=sorted((x1,x2))
        y=y1
        for sid,cx,cy,half_w,half_h,diamond in obstacles:
            if diamond:
                dy=abs(y-cy)
                if dy>=half_h:
                    continue
                extent=half_w*(1-dy/half_h)
                left,right=cx-extent,cx+extent
            else:
                if not cy-half_h+1e-7<y<cy+half_h-1e-7:
                    continue
                left,right=cx-half_w,cx+half_w
            if max(low,left+1e-7)<min(high,right-1e-7):
                return True
    elif abs(x2-x1)<1e-7:
        low,high=sorted((y1,y2))
        x=x1
        for sid,cx,cy,half_w,half_h,diamond in obstacles:
            if diamond:
                dx=abs(x-cx)
                if dx>=half_w:
                    continue
                extent=half_h*(1-dx/half_w)
                top,bottom=cy-extent,cy+extent
            else:
                if not cx-half_w+1e-7<x<cx+half_w-1e-7:
                    continue
                top,bottom=cy-half_h,cy+half_h
            if max(low,top+1e-7)<min(high,bottom-1e-7):
                return True
    else:
        raise ValueError("Orthogonal router received a diagonal segment")
    return False

def _route_ports(page_num,step,branch=None):
    cx,cy=node_center(page_num,step)
    width,height=node_size(step)
    result=[]

    def add(side,offset=0):
        if side=="E":
            x,y=cx+width/2*(1-abs(offset)/(height/2)) if step.startswith("D") else cx+width/2,cy+offset
            lead=(x+ROUTE_LEAD,y)
            axis=0
        elif side=="W":
            x,y=cx-width/2*(1-abs(offset)/(height/2)) if step.startswith("D") else cx-width/2,cy+offset
            lead=(x-ROUTE_LEAD,y)
            axis=0
        elif side=="N":
            x,y=cx+offset,cy-height/2*(1-abs(offset)/(width/2)) if step.startswith("D") else cy-height/2
            lead=(x,y-ROUTE_LEAD)
            axis=1
        else:
            x,y=cx+offset,cy+height/2*(1-abs(offset)/(width/2)) if step.startswith("D") else cy+height/2
            lead=(x,y+ROUTE_LEAD)
            axis=1
        result.append({"anchor":(round(x,3),round(y,3)),
                       "lead":(round(lead[0],3),round(lead[1],3)),
                       "axis":axis,"side":side,"offset":offset})

    if branch and step.startswith("D"):
        sx,sy=cx,cy
        tx,ty=node_center(page_num,branch[0])
        direction=1 if tx>sx else (-1 if tx<sx else (-1 if branch[1]=="YES" else 1))
        side="E" if direction>0 else "W"
        add(side,-32 if branch[1]=="YES" else 32)
        return result
    for side in ("E","W"):
        for offset in (0,-18,18):
            add(side,offset)
    for side in ("N","S"):
        for offset in (0,-30,30):
            add(side,offset)
    return result

def _route_crossing_cost(first,last,occupied):
    ax,ay=first
    bx,by=last
    horizontal=abs(ay-by)<1e-7
    cost=0
    for (cx,cy),(dx,dy) in occupied:
        old_horizontal=abs(cy-dy)<1e-7
        if horizontal==old_horizontal:
            if horizontal and abs(ay-cy)<1e-7:
                overlap=max(0,min(max(ax,bx),max(cx,dx))-max(min(ax,bx),min(cx,dx)))
                if overlap>1:
                    cost+=overlap*5+24
            elif not horizontal and abs(ax-cx)<1e-7:
                overlap=max(0,min(max(ay,by),max(cy,dy))-max(min(ay,by),min(cy,dy)))
                if overlap>1:
                    cost+=overlap*5+24
        else:
            hx1,hx2=(ax,bx) if horizontal else (cx,dx)
            hy=ay if horizontal else cy
            vx=cx if horizontal else ax
            vy1,vy2=(cy,dy) if horizontal else (ay,by)
            if min(hx1,hx2)+1e-7<vx<max(hx1,hx2)-1e-7 and min(vy1,vy2)+1e-7<hy<max(vy1,vy2)-1e-7:
                cost+=2200
    return cost

def _simplify_route(points):
    result=[]
    for point in points:
        point=(round(point[0],3),round(point[1],3))
        if result and abs(point[0]-result[-1][0])<1e-7 and abs(point[1]-result[-1][1])<1e-7:
            continue
        result.append(point)
        while len(result)>=3:
            a,b,c=result[-3:]
            if (abs(a[0]-b[0])<1e-7 and abs(b[0]-c[0])<1e-7) or (abs(a[1]-b[1])<1e-7 and abs(b[1]-c[1])<1e-7):
                result.pop(-2)
            else:
                break
    return result

def _find_orthogonal_route(page_num,ids,source,target,occupied=()):
    obstacles=_route_obstacles(page_num,ids,source,target)
    branch_labels=decision_labels(source,rows[source]["next"]) if source.startswith("D") else {}
    source_branch=(target,branch_labels[target]) if target in branch_labels else None
    starts=_route_ports(page_num,source,source_branch)
    goals=_route_ports(page_num,target)
    starts=[p for p in starts if not _segment_blocked(p["anchor"],p["lead"],
             [o for o in obstacles if o[0]!=source])]
    goals=[p for p in goals if not _segment_blocked(p["anchor"],p["lead"],
             [o for o in obstacles if o[0]!=target])]
    if not starts or not goals:
        raise RuntimeError(f"No clear shape-boundary ports for connector {source} → {target}")
    _,_,cols,_=next(group for group in PAGES if group[1]==page_num)
    page_w,page_h=page_size(cols)
    xs={4.0,page_w-4.0}
    ys={4.0,page_h-4.0}
    for sid,cx,cy,half_w,half_h,diamond in obstacles:
        xs.update((max(4.0,cx-half_w),min(page_w-4.0,cx+half_w)))
        ys.update((max(4.0,cy-half_h),min(page_h-4.0,cy+half_h)))
    for port in starts+goals:
        xs.add(port["lead"][0]); ys.add(port["lead"][1])
    xs=sorted(xs); ys=sorted(ys)
    x_index={x:i for i,x in enumerate(xs)}
    y_index={y:i for i,y in enumerate(ys)}
    goals_by_point={p["lead"]:p for p in goals}
    goal_coords=list(goals_by_point)
    queue=[]
    distance={}
    previous={}
    serial=0
    for port in starts:
        point=port["lead"]
        state=(x_index[point[0]],y_index[point[1]],port["axis"])
        if state in distance:
            continue
        distance[state]=0
        previous[state]=None
        heuristic=min(abs(point[0]-g[0])+abs(point[1]-g[1]) for g in goal_coords)
        heapq.heappush(queue,(heuristic,0,serial,state))
        serial+=1
    best_goal=None
    best_total=float("inf")
    visibility_cache={}
    while queue:
        estimate,cost,_,state=heapq.heappop(queue)
        if cost!=distance.get(state):
            continue
        if estimate>=best_total:
            break
        ix,iy,direction=state
        point=(xs[ix],ys[iy])
        if point in goals_by_point:
            goal=goals_by_point[point]
            total=cost+(ROUTE_BEND_COST if direction!=goal["axis"] else 0)
            if total<best_total:
                best_goal=state
                best_total=total
        neighbors=[]
        if ix>0: neighbors.append((ix-1,iy,0))
        if ix+1<len(xs): neighbors.append((ix+1,iy,0))
        if iy>0: neighbors.append((ix,iy-1,1))
        if iy+1<len(ys): neighbors.append((ix,iy+1,1))
        for nx,ny,next_direction in neighbors:
            next_point=(xs[nx],ys[ny])
            segment=(point,next_point)
            key=tuple(sorted(segment))
            blocked=visibility_cache.get(key)
            if blocked is None:
                blocked=_segment_blocked(point,next_point,obstacles)
                visibility_cache[key]=blocked
            if blocked:
                continue
            length=abs(next_point[0]-point[0])+abs(next_point[1]-point[1])
            turn=ROUTE_BEND_COST if direction!=next_direction else 0
            new_cost=cost+length+turn+_route_crossing_cost(point,next_point,occupied)
            next_state=(nx,ny,next_direction)
            if new_cost>=distance.get(next_state,float("inf")):
                continue
            distance[next_state]=new_cost
            previous[next_state]=state
            heuristic=min(abs(next_point[0]-g[0])+abs(next_point[1]-g[1]) for g in goal_coords)
            heapq.heappush(queue,(new_cost+heuristic,new_cost,serial,next_state))
            serial+=1
    if best_goal is None:
        raise RuntimeError(f"No orthogonal route found for connector {source} → {target}")
    states=[]
    current=best_goal
    while current is not None:
        states.append(current)
        current=previous[current]
    states.reverse()
    path=[(xs[ix],ys[iy]) for ix,iy,_ in states]
    start_point=path[0]
    start_port=next(p for p in starts if p["lead"]==start_point and
                    (x_index[p["lead"][0]],y_index[p["lead"][1]],p["axis"])==states[0])
    end_point=path[-1]
    end_port=goals_by_point[end_point]
    return _simplify_route([start_port["anchor"]]+path+[end_port["anchor"]])

def _route_points(page_num,source,target,source_port=None,target_port=None):
    ids=next(group[3] for group in PAGES if group[1]==page_num)
    return _find_orthogonal_route(page_num,ids,source,target)

def _route_segments_intersect(first,second):
    a,b=first
    c,d=second
    horizontal=abs(a[1]-b[1])<1e-7
    other_horizontal=abs(c[1]-d[1])<1e-7
    if horizontal==other_horizontal:
        if horizontal and abs(a[1]-c[1])<1e-7:
            return min(max(a[0],b[0]),max(c[0],d[0]))-max(min(a[0],b[0]),min(c[0],d[0]))>1
        if not horizontal and abs(a[0]-c[0])<1e-7:
            return min(max(a[1],b[1]),max(c[1],d[1]))-max(min(a[1],b[1]),min(c[1],d[1]))>1
        return False
    h1,h2=(a,b) if horizontal else (c,d)
    v1,v2=(c,d) if horizontal else (a,b)
    x,y=v1[0],h1[1]
    return (min(h1[0],h2[0])+1e-6<x<max(h1[0],h2[0])-1e-6 and
            min(v1[1],v2[1])+1e-6<y<max(v1[1],v2[1])-1e-6)

def _route_intersection_count(routes):
    edges=list(routes.items())
    count=0
    for i,((source,target),points) in enumerate(edges):
        for (other_source,other_target),other_points in edges[i+1:]:
            if {source,target}&{other_source,other_target}:
                continue
            if any(_route_segments_intersect(first,second)
                   for first in zip(points,points[1:])
                   for second in zip(other_points,other_points[1:])):
                count+=1
    return count

def _route_length(routes):
    return sum(abs(first[0]-last[0])+abs(first[1]-last[1])
               for points in routes.values()
               for first,last in zip(points,points[1:]))

def _routes_for_page(page_num,ids):
    if page_num in _ROUTE_CACHE:
        return _ROUTE_CACHE[page_num]
    routes={}
    occupied=[]
    for source,target,label,exception,dotted in _edge_specs(page_num,ids):
        if source.startswith("PORT_"):
            letter=source.split("_")[1]
            points=_port_entry_points(page_num,letter,target,next(g[2] for g in PAGES if g[1]==page_num))
        else:
            points=_find_orthogonal_route(page_num,ids,source,target,occupied)
        routes[(source,target)]=points
        occupied.extend(zip(points,points[1:]))
    for _ in range(2):
        changed=False
        for source,target,*_ in _edge_specs(page_num,ids):
            if source.startswith("PORT_"):
                continue
            others={edge:points for edge,points in routes.items()
                    if edge!=(source,target) and not ({source,target}&set(edge))}
            occupied=[segment for points in others.values()
                      for segment in zip(points,points[1:])]
            candidate=_find_orthogonal_route(page_num,ids,source,target,occupied)
            original=routes[(source,target)]
            current_score=(_route_intersection_count(routes),_route_length(routes))
            routes[(source,target)]=candidate
            candidate_score=(_route_intersection_count(routes),_route_length(routes))
            if candidate_score<current_score:
                changed=True
            else:
                routes[(source,target)]=original
        if not changed:
            break
    _ROUTE_CACHE[page_num]=routes
    return routes

def _validate_page_routes(page_num,ids):
    routes=_routes_for_page(page_num,ids)
    expected={(source,target) for source,target,*_ in _edge_specs(page_num,ids)}
    if set(routes)!=expected:
        raise RuntimeError(f"Connector inventory changed on page {page_num}.")
    for (source,target),points in routes.items():
        if len(points)<2:
            raise RuntimeError(f"Connector {source} → {target} has no route.")
        if source in rows and not _point_on_shape(page_num,source,points[0]):
            raise RuntimeError(f"Connector {source} → {target} misses its source boundary.")
        if target in rows and not _point_on_shape(page_num,target,points[-1]):
            raise RuntimeError(f"Connector {source} → {target} misses its destination boundary.")
        obstacles=_route_obstacles(page_num,ids,source,target)
        for i,(first,last) in enumerate(zip(points,points[1:])):
            if abs(first[0]-last[0])>1e-7 and abs(first[1]-last[1])>1e-7:
                raise RuntimeError(f"Connector {source} → {target} is not orthogonal.")
            ignore=set()
            if source in rows and i==0:
                ignore.add(source)
            if target in rows and i==len(points)-2:
                ignore.add(target)
            blockers=[obstacle for obstacle in obstacles if obstacle[0] not in ignore]
            if _segment_blocked(first,last,blockers):
                raise RuntimeError(f"Connector {source} → {target} crosses a workflow shape.")
    for source in (sid for sid in ids if sid.startswith("D")):
        branch_targets=decision_labels(source,rows[source]["next"])
        routed={target for edge_source,target in routes if edge_source==source}
        if set(branch_targets)!=routed:
            raise RuntimeError(f"Decision branch destinations changed for {source}.")
        for target,branch in branch_targets.items():
            label=_visible_edge_label(source,target,branch_targets)
            if not label.startswith(branch):
                raise RuntimeError(f"{source} {branch} label is missing from its connector.")
    return len(routes)

def _point_on_shape(page_num,step,point):
    cx,cy=node_center(page_num,step)
    width,height=node_size(step)
    x,y=point
    if step.startswith("D"):
        return abs(abs(x-cx)/(width/2)+abs(y-cy)/(height/2)-1)<1e-5
    return (abs(abs(x-cx)-width/2)<1e-5 and abs(y-cy)<=height/2+1e-5) or \
           (abs(abs(y-cy)-height/2)<1e-5 and abs(x-cx)<=width/2+1e-5)

def _page_port(page_num, letter, col_count, exit_port):
    w, h = page_size(col_count)
    lane, row = {
        "A": ("L3", "A"), "B": ("L7","A"), "C": ("L6","A"), "D": ("L2","A")
    }[letter]
    y = TOP + LANE_INDEX[lane] * LANE_H + ROW_Y[row]
    x = w - 42 if exit_port else LEFT - 25
    return x, y

def _hex_rgb(color):
    return tuple(int(color[i:i+2],16)/255 for i in (1,3,5))

def _arrow_end(points):
    a, b = points[-2], points[-1]
    dx, dy = b[0]-a[0], b[1]-a[1]
    length = max((dx*dx+dy*dy)**0.5, 0.01)
    ux, uy = dx/length, dy/length
    px, py = -uy, ux
    size, wing = 12, 6
    return [b, (b[0]-ux*size+px*wing, b[1]-uy*size+py*wing),
            (b[0]-ux*size-px*wing, b[1]-uy*size-py*wing)]

def _drawio_edge(page_num, edge_id, source, target, label, exception, dotted, pts, arrow=True):
    style = ("edgeStyle=orthogonalEdgeStyle;rounded=1;jettySize=auto;html=1;"
             "endArrow=block;endFill=1;strokeWidth=2;fontFamily=Arial;fontSize=12;")
    if dotted:
        style += "dashed=1;dashPattern=1 5;strokeColor=#666666;"
    elif exception:
        style += "dashed=1;dashPattern=8 4;strokeColor=#B85450;"
    else:
        style += "strokeColor=#263746;"
    if not arrow:
        style += "endArrow=none;"
    points = "".join(f'<mxPoint x="{x:.1f}" y="{y:.1f}"/>' for x,y in pts[1:-1])
    label_value = escape(label)
    return (f'<mxCell id="{edge_id}" value="{label_value}" style="{escape(style)}" '
            f'edge="1" parent="1" source="{escape(source)}" target="{escape(target)}">'
            f'<mxGeometry relative="1" as="geometry"><Array as="points">{points}</Array>'
            f'</mxGeometry></mxCell>')

def _drawio_node(sid, page_num):
    r = rows[sid]
    cx, cy = node_center(page_num, sid)
    w, h = node_size(sid)
    x, y = cx-w/2, cy-h/2
    value = f"<b>{escape(sid)}</b><br>{escape(r['process'])}"
    if sid.startswith("D"):
        value = f"<b>{escape(sid)}</b><br>" + "<br>".join(
            escape(line) for line in decision_lines(sid)[1:])
        style = ("shape=rhombus;html=1;whiteSpace=wrap;fillColor=#FFFFFF;"
                 "strokeColor=#1F3864;strokeWidth=2;fontFamily=Arial;fontSize=17;"
                 "align=center;verticalAlign=middle;spacing=8;")
    elif sid == "START":
        style = ("ellipse;html=1;whiteSpace=wrap;fillColor=#D5E8D4;"
                 "strokeColor=#82B366;strokeWidth=2;fontFamily=Arial;fontSize=17;"
                 "align=center;verticalAlign=middle;")
    elif sid.startswith("E"):
        style = ("rounded=1;arcSize=50;html=1;whiteSpace=wrap;fillColor=#FCE8E6;"
                 "strokeColor=#C00000;strokeWidth=3;fontFamily=Arial;fontSize=17;"
                 "align=center;verticalAlign=middle;")
    else:
        lane_i = LANE_INDEX[r["lane"]]
        _, _, fill, stroke = LANES[lane_i]
        border = "#B85450" if r["row"] == "B" else stroke
        dash = "dashed=1;dashPattern=8 4;" if r["row"] == "B" else ""
        rounding = "rounded=1;arcSize=12;" if sid in human else "rounded=0;"
        style = (f"{rounding}html=1;whiteSpace=wrap;fillColor={fill};"
                 f"strokeColor={border};strokeWidth=2;{dash}"
                 "fontFamily=Arial;fontSize=17;align=center;verticalAlign=middle;"
                 "spacing=8;")
    return xml_vertex(sid, value, round(x,1), round(y,1), w, h, style)

def _build_drawio(path):
    chunks = ['<mxfile host="app.diagrams.net" agent="GitHub Copilot" version="24.7.17" type="device">']
    for title, page_num, cols, ids in PAGE_GROUPS:
        w,h = page_size(cols)
        chunks.append(f'<diagram id="page{page_num}" name="{escape(title)}"><mxGraphModel '
                      f'dx="{w}" dy="{h}" grid="1" gridSize="10" guides="1" tooltips="1" '
                      f'connect="1" arrows="1" fold="1" page="1" pageScale="1" '
                      f'pageWidth="{w}" pageHeight="{h}" math="0" shadow="0"><root>'
                      '<mxCell id="0"/><mxCell id="1" parent="0"/>')
        chunks.append(xml_vertex(f"title{page_num}",
            f"<b>{escape(TITLE)} — {escape(title)}</b>", LEFT, 22, w-LEFT-40, 42,
            "text;html=1;align=left;verticalAlign=middle;fontFamily=Arial;fontSize=28;"
            "fontColor=#1F3864;strokeColor=none;fillColor=none;"))
        chunks.append(xml_vertex(f"meta{page_num}",
            f"Business process map  |  Version 1.0  |  {DATE}", LEFT, 68, w-LEFT-40, 28,
            "text;html=1;align=left;verticalAlign=middle;fontFamily=Arial;fontSize=15;"
            "fontColor=#4B5563;strokeColor=none;fillColor=none;"))
        for i,(code,name,fill,stroke) in enumerate(LANES):
            y = TOP+i*LANE_H
            chunks.append(xml_vertex(f"lane{page_num}_{code}", escape(name), 0,y,LEFT-8,LANE_H,
                f"rounded=0;whiteSpace=wrap;html=1;fontFamily=Arial;fontSize=18;fontStyle=1;"
                f"align=center;verticalAlign=middle;fillColor={fill};strokeColor={stroke};strokeWidth=2;"))
            chunks.append(xml_vertex(f"bg{page_num}_{code}", "", LEFT-8,y,w-LEFT+8,LANE_H,
                "rounded=0;whiteSpace=wrap;html=1;fillColor=#FBFCFE;strokeColor=#B7C1CC;strokeWidth=1;"))
            # Row divider and labels make the normal/exception tracks explicit.
            chunks.append(f'<mxCell id="divider{page_num}_{code}" style="endArrow=none;strokeColor=#D7DDE5;dashed=1;dashPattern=2 4;" edge="1" parent="1"><mxGeometry relative="1" as="geometry"><mxPoint x="{LEFT-8}" y="{y+LANE_H/2}" as="sourcePoint"/><mxPoint x="{w-8}" y="{y+LANE_H/2}" as="targetPoint"/></mxGeometry></mxCell>')
            chunks.append(xml_vertex(f"rowA{page_num}_{code}", "A · NORMAL", LEFT, y+20, 85, 22,
                "text;html=1;align=left;verticalAlign=middle;fontFamily=Arial;fontSize=11;fontStyle=1;fontColor=#64748B;strokeColor=none;fillColor=none;"))
            chunks.append(xml_vertex(f"rowB{page_num}_{code}", "B · EXCEPTION", LEFT, y+LANE_H/2+8, 105, 22,
                "text;html=1;align=left;verticalAlign=middle;fontFamily=Arial;fontSize=11;fontStyle=1;fontColor=#B85450;strokeColor=none;fillColor=none;"))
        for sid in sorted(ids, key=lambda x: (rows[x]["col"], x)):
            chunks.append(_drawio_node(sid,page_num))
        routes=_routes_for_page(page_num,ids)
        edge_no=1
        for source,target,label,exception,dotted in _edge_specs(page_num,ids):
            if source.startswith("PORT_"):
                letter=source.split("_")[1]
                port=_page_port(page_num,letter,cols,False)
                points=routes[(source,target)]
                # The entry circle is a native node, and the incoming edge remains editable.
                sid=f"port{page_num}_{letter}"
                if not any(f'id="{sid}"' in x for x in chunks):
                    chunks.append(xml_vertex(sid,letter,port[0]-14,port[1]-14,28,28,
                        "ellipse;html=1;whiteSpace=wrap;fillColor=#FFFFFF;strokeColor=#1F3864;strokeWidth=2;fontFamily=Arial;fontSize=14;fontStyle=1;"))
                chunks.append(_drawio_edge(page_num,f"edge{page_num}_{edge_no}",sid,target,"",
                                           exception,dotted,points))
                if label:
                    lx,ly=_edge_label_center(page_num,source,target,label,points,ids)
                    label_width=_branch_label_width(label)
                    chunks.append(xml_vertex(f"edgeLabel{page_num}_{edge_no}",escape(label),
                        round(lx-label_width/2,1),round(ly-9,1),label_width,18,
                        "text;html=1;align=center;verticalAlign=middle;fontFamily=Arial;"
                        "fontSize=12;fontStyle=2;fontColor=#333333;strokeColor=none;fillColor=#FFFFFF;"))
            else:
                points=routes[(source,target)]
                chunks.append(_drawio_edge(page_num,f"edge{page_num}_{edge_no}",source,target,"",
                                           exception,dotted,points))
                if label:
                    lx,ly=_edge_label_center(page_num,source,target,label,points,ids)
                    label_width=_branch_label_width(label)
                    chunks.append(xml_vertex(f"edgeLabel{page_num}_{edge_no}",escape(label),
                        round(lx-label_width/2,1),round(ly-9,1),label_width,18,
                        "text;html=1;align=center;verticalAlign=middle;fontFamily=Arial;"
                        "fontSize=12;fontStyle=2;fontColor=#333333;strokeColor=none;fillColor=#FFFFFF;"))
            edge_no+=1
        for (source,target),(letter,label) in OFFPAGE_OUT.get(page_num,{}).items():
            port_id=f"port{page_num}_{letter}"
            port=_page_port(page_num,letter,cols,True)
            if not any(f'id="{port_id}"' in x for x in chunks):
                chunks.append(xml_vertex(port_id,letter,port[0]-14,port[1]-14,28,28,
                    "ellipse;html=1;whiteSpace=wrap;fillColor=#FFFFFF;strokeColor=#1F3864;strokeWidth=2;fontFamily=Arial;fontSize=14;fontStyle=1;"))
            pts=_port_exit_points(page_num,source,letter,cols)
            chunks.append(_drawio_edge(page_num,f"edge{page_num}_{edge_no}",source,port_id,label,
                                       False,False,pts))
            edge_no+=1
        if page_num == 1:
            chunks.append(xml_vertex("legend1",
                "<b>Legend</b><br>Rounded: human action · Square: automated action"
                "<br>Diamond: decision · Dashed red: exception path"
                "<br>Dotted grey: notification / async · A/B: normal / exception row",
                w-720, h-90, 690, 70,
                "rounded=1;html=1;whiteSpace=wrap;align=left;verticalAlign=middle;"
                "spacingLeft=12;fillColor=#FFFFFF;strokeColor=#CBD5E1;fontFamily=Arial;"
                "fontSize=13;fontColor=#334155;"))
        chunks.append('</root></mxGraphModel></diagram>')
    chunks.append('</mxfile>')
    with open(path,"w",encoding="utf-8") as f:
        f.write("\n".join(chunks))

def _pdf_insert_shape(page, sid, rect, fill, stroke, fontname, boldname):
    border = stroke
    if sid.startswith("D"):
        x0,y0,x1,y1=rect
        points=[fitz.Point((x0+x1)/2,y0),fitz.Point(x1,(y0+y1)/2),
                fitz.Point((x0+x1)/2,y1),fitz.Point(x0,(y0+y1)/2),fitz.Point((x0+x1)/2,y0)]
        page.draw_polyline(points,color=(31/255,56/255,100/255),fill=(1,1,1),width=1.6,closePath=True,overlay=True)
    elif sid == "START":
        page.draw_oval(rect,color=border,fill=fill,width=1.5,overlay=True)
    elif sid.startswith("E"):
        _pdf_rounded_rect(page,rect,16,(192/255,0,0),fill,2.2)
    elif sid in human:
        _pdf_rounded_rect(page,rect,8,border,fill,1.5,
                          "6 3" if rows[sid]["row"]=="B" else None)
    else:
        page.draw_rect(rect,color=border,fill=fill,width=1.5,
                       dashes="6 3" if rows[sid]["row"]=="B" else None,overlay=True)

def _pdf_rounded_rect(page,rect,radius,color,fill,width,dashes=None):
    x0,y0,x1,y1=rect
    r=min(radius,(x1-x0)/2,(y1-y0)/2)
    k=0.55228475
    shape=page.new_shape()
    shape.draw_line((x0+r,y0),(x1-r,y0))
    shape.draw_bezier((x1-r,y0),(x1-r+k*r,y0),(x1,y0+r-k*r),(x1,y0+r))
    shape.draw_line((x1,y0+r),(x1,y1-r))
    shape.draw_bezier((x1,y1-r),(x1,y1-r+k*r),(x1-r+k*r,y1),(x1-r,y1))
    shape.draw_line((x1-r,y1),(x0+r,y1))
    shape.draw_bezier((x0+r,y1),(x0+r-k*r,y1),(x0,y1-r+k*r),(x0,y1-r))
    shape.draw_line((x0,y1-r),(x0,y0+r))
    shape.draw_bezier((x0,y0+r),(x0,y0+r-k*r),(x0+r-k*r,y0),(x0+r,y0))
    shape.finish(color=color,fill=fill,width=width,dashes=dashes,closePath=True)
    shape.commit(overlay=True)

def _draw_pdf_edge(page, points, label, exception, dotted):
    color=(0.40,0.40,0.40) if dotted else ((0.72,0.33,0.31) if exception else (0.15,0.22,0.29))
    pts=[fitz.Point(x*SCALE_PT,y*SCALE_PT) for x,y in points]
    dash="1 3" if dotted else ("6 4" if exception else None)
    page.draw_polyline(pts,color=color,width=1.25,dashes=dash,closePath=False,overlay=True)
    tip,left,right=_arrow_end(points)
    tri=[fitz.Point(x*SCALE_PT,y*SCALE_PT) for x,y in (tip,left,right,tip)]
    page.draw_polyline(tri,color=color,fill=color,width=0.8,closePath=True,overlay=True)
    if label:
        f=fitz.Font(fontfile=font_italic)
        p1,p2=points[0],points[-1]
        lx=(p1[0]+p2[0])/2*SCALE_PT
        ly=(p1[1]+p2[1])/2*SCALE_PT-5
        text=label
        tw=f.text_length(text,fontsize=8.5)
        rect=fitz.Rect(lx-tw/2-3,ly-9,lx+tw/2+3,ly+3)
        page.draw_rect(rect,color=None,fill=(1,1,1),overlay=True)
        page.insert_textbox(rect,text,fontname="ArialI",fontsize=8.5,color=(0.18,0.2,0.23),
                            align=fitz.TEXT_ALIGN_CENTER,overlay=True)

def _draw_pdf_positioned_label(page,lx,ly,label):
    font=fitz.Font(fontfile=font_italic)
    width=font.text_length(label,fontsize=8.5)/SCALE_PT+10
    rect=fitz.Rect((lx-width/2)*SCALE_PT,(ly-8)*SCALE_PT,
                  (lx+width/2)*SCALE_PT,(ly+8)*SCALE_PT)
    page.draw_rect(rect,color=None,fill=(1,1,1),overlay=True)
    page.insert_textbox(rect,label,fontname="ArialI",fontsize=8.5,
                       color=(0.18,0.2,0.23),align=fitz.TEXT_ALIGN_CENTER,
                       overlay=True)

def _draw_pdf_decision_text(page,step,cx,cy):
    lines=decision_lines(step)
    regular=fitz.Font(fontfile=font_reg)
    bold=fitz.Font(fontfile=font_bold)
    center_x=cx*SCALE_PT
    center_y=cy*SCALE_PT
    half_width=DIAMOND_W*SCALE_PT/2
    half_height=DIAMOND_H*SCALE_PT/2
    line_height=14.5
    padding=8.5
    for i,line in enumerate(lines):
        size=13.0 if i==0 else 12.5
        font=bold if i==0 else regular
        dy=(i-(len(lines)-1)/2)*line_height
        allowed=2*half_width*(1-(abs(dy)+size/2)/half_height)-2*padding
        width=font.text_length(line,fontsize=size)
        if width>allowed:
            raise RuntimeError(f"{step} line {i+1} exceeds diamond interior by {width-allowed:.1f} pt")
        baseline=center_y+dy+(font.ascender+font.descender)/2*size
        page.insert_text((center_x-width/2,baseline),line,
                         fontname="ArialB" if i==0 else "Arial",fontsize=size,
                         color=(0.08,0.10,0.13),overlay=True)

def _draw_pdf_page(doc, title, page_num, cols, ids):
    units_w,units_h=page_size(cols)
    page=doc.new_page(width=units_w*SCALE_PT,height=units_h*SCALE_PT)
    page.insert_font(fontname="Arial",fontfile=font_reg)
    page.insert_font(fontname="ArialB",fontfile=font_bold)
    page.insert_font(fontname="ArialI",fontfile=font_italic)
    page.draw_rect(page.rect,color=None,fill=(1,1,1),overlay=True)
    page.insert_text((LEFT*SCALE_PT,36*SCALE_PT),f"{TITLE} — {title}",
                     fontname="ArialB",fontsize=20,color=(31/255,56/255,100/255))
    page.insert_text((LEFT*SCALE_PT,72*SCALE_PT),
                     f"Business process map   |   Version 1.0   |   {DATE}   |   Page {page_num} of 3",
                     fontname="Arial",fontsize=10,color=(0.29,0.33,0.38))
    for i,(code,name,fill_hex,stroke_hex) in enumerate(LANES):
        y=TOP+i*LANE_H
        head=fitz.Rect(0,y*SCALE_PT,(LEFT-8)*SCALE_PT,(y+LANE_H)*SCALE_PT)
        body=fitz.Rect((LEFT-8)*SCALE_PT,y*SCALE_PT,(units_w-8)*SCALE_PT,(y+LANE_H)*SCALE_PT)
        page.draw_rect(body,color=(0.72,0.76,0.80),fill=(0.985,0.99,0.997),width=0.65,overlay=True)
        page.draw_rect(head,color=_hex_rgb(stroke_hex),fill=_hex_rgb(fill_hex),width=1.4,overlay=True)
        page.draw_line(((LEFT-8)*SCALE_PT,(y+LANE_H/2)*SCALE_PT),
                       ((units_w-8)*SCALE_PT,(y+LANE_H/2)*SCALE_PT),
                       color=(0.84,0.87,0.90),width=0.55,dashes="2 3",overlay=True)
        headtext=fitz.Rect(9*SCALE_PT,(y+LANE_H/2-40)*SCALE_PT,
                           (LEFT-16)*SCALE_PT,(y+LANE_H/2+40)*SCALE_PT)
        page.insert_textbox(headtext,name,fontname="ArialB",fontsize=12,color=(0.12,0.16,0.20),
                            align=fitz.TEXT_ALIGN_CENTER)
        page.insert_text(((LEFT+4)*SCALE_PT,(y+24)*SCALE_PT),"A | NORMAL",
                         fontname="ArialB",fontsize=7.5,color=(0.39,0.44,0.50))
        page.insert_text(((LEFT+4)*SCALE_PT,(y+LANE_H/2+20)*SCALE_PT),"B | EXCEPTION",
                         fontname="ArialB",fontsize=7.5,color=(0.72,0.33,0.31))
    # Native vector backgrounds and nodes.
    for sid in ids:
        r=rows[sid]
        cx,cy=node_center(page_num,sid)
        nw,nh=node_size(sid)
        rect=fitz.Rect((cx-nw/2)*SCALE_PT,(cy-nh/2)*SCALE_PT,
                       (cx+nw/2)*SCALE_PT,(cy+nh/2)*SCALE_PT)
        if sid.startswith("D"):
            fill=(1,1,1); stroke=(31/255,56/255,100/255)
        elif sid=="START":
            fill=_hex_rgb("#D5E8D4"); stroke=_hex_rgb("#82B366")
        elif sid.startswith("E"):
            fill=_hex_rgb("#FCE8E6"); stroke=(192/255,0,0)
        else:
            _,_,fill_hex,stroke_hex=LANES[LANE_INDEX[r["lane"]]]
            fill=_hex_rgb(fill_hex)
            stroke=_hex_rgb("#B85450" if r["row"]=="B" else stroke_hex)
        _pdf_insert_shape(page,sid,rect,fill,stroke,"Arial","ArialB")
    routes=_routes_for_page(page_num,ids)
    for source,target,label,exception,dotted in _edge_specs(page_num,ids):
        if source.startswith("PORT_"):
            letter=source.split("_")[1]
            pts=routes[(source,target)]
        else:
            pts=routes[(source,target)]
        _draw_pdf_edge(page,pts,"",exception,dotted)
    for (source,target),(letter,label) in OFFPAGE_OUT.get(page_num,{}).items():
        _draw_pdf_edge(page,_port_exit_points(page_num,source,letter,cols),
                       label,False,False)
    # Repaint node fills and text above connectors to keep labels unobstructed.
    for sid in ids:
        r=rows[sid]
        cx,cy=node_center(page_num,sid)
        nw,nh=node_size(sid)
        rect=fitz.Rect((cx-nw/2)*SCALE_PT,(cy-nh/2)*SCALE_PT,
                       (cx+nw/2)*SCALE_PT,(cy+nh/2)*SCALE_PT)
        if sid.startswith("D"):
            fill=(1,1,1)
        elif sid=="START":
            fill=_hex_rgb("#D5E8D4")
        elif sid.startswith("E"):
            fill=_hex_rgb("#FCE8E6")
        else:
            fill=_hex_rgb(LANES[LANE_INDEX[r["lane"]]][2])
        _pdf_insert_shape(page,sid,rect,fill,
                          (31/255,56/255,100/255) if sid.startswith("D") else
                          ((192/255,0,0) if sid.startswith("E") else
                           (_hex_rgb("#82B366") if sid=="START" else
                            _hex_rgb("#B85450" if r["row"]=="B" else LANES[LANE_INDEX[r["lane"]]][3]))),
                          "Arial","ArialB")
        if sid.startswith("D"):
            _draw_pdf_decision_text(page,sid,cx,cy)
            continue
        pad_x=12*SCALE_PT
        top=(cy-nh/2+9)*SCALE_PT
        text_rect=fitz.Rect((cx-nw/2)*SCALE_PT+pad_x,top,
                            (cx+nw/2)*SCALE_PT-pad_x,(cy+nh/2-7)*SCALE_PT)
        title_h=18*SCALE_PT
        step_font=fitz.Font(fontfile=font_bold)
        page.insert_text((text_rect.x0+(text_rect.width-
                         step_font.text_length(sid,fontsize=12.5))/2,
                         text_rect.y0+12.8),sid,fontname="ArialB",fontsize=12.5,
                         color=(0.08,0.10,0.13),overlay=True)
        body_rect=fitz.Rect(text_rect.x0,text_rect.y0+title_h,text_rect.x1,text_rect.y1)
        result=page.insert_textbox(body_rect,r["process"],fontname="Arial",fontsize=FONT_SIZE_PT,
                                   lineheight=1.08,color=(0.10,0.12,0.15),
                                   align=fitz.TEXT_ALIGN_CENTER,overlay=True)
        if result < -0.5:
            raise RuntimeError(f"Text does not fit in {sid} on page {page_num}: {result:.1f} pt overflow")
    for source,target,label,exception,dotted in _edge_specs(page_num,ids):
        if label:
            _draw_pdf_positioned_label(
                page,*_edge_label_center(page_num,source,target,label,routes[(source,target)],ids),label)
    # Port circles and legend are native vector shapes.
    for (source,target),(letter,label) in OFFPAGE_OUT.get(page_num,{}).items():
        port=_page_port(page_num,letter,cols,True)
        rect=fitz.Rect((port[0]-14)*SCALE_PT,(port[1]-14)*SCALE_PT,
                       (port[0]+14)*SCALE_PT,(port[1]+14)*SCALE_PT)
        page.draw_oval(rect,color=(31/255,56/255,100/255),fill=(1,1,1),width=1.5,overlay=True)
        page.insert_text((rect.x0+rect.width/2-2.7,rect.y0+rect.height/2+3.5),letter,
                         fontname="ArialB",fontsize=10,color=(31/255,56/255,100/255))
    for letter in OFFPAGE_IN.get(page_num,{}):
        port=_page_port(page_num,letter,cols,False)
        rect=fitz.Rect((port[0]-14)*SCALE_PT,(port[1]-14)*SCALE_PT,
                       (port[0]+14)*SCALE_PT,(port[1]+14)*SCALE_PT)
        page.draw_oval(rect,color=(31/255,56/255,100/255),fill=(1,1,1),width=1.5,overlay=True)
        page.insert_text((rect.x0+rect.width/2-2.7,rect.y0+rect.height/2+3.5),letter,
                         fontname="ArialB",fontsize=10,color=(31/255,56/255,100/255))
    if page_num==1:
        legend=fitz.Rect((units_w-760)*SCALE_PT,(units_h-88)*SCALE_PT,
                         (units_w-28)*SCALE_PT,(units_h-20)*SCALE_PT)
        _pdf_rounded_rect(page,legend,5,(0.78,0.82,0.87),(1,1,1),0.8)
        page.insert_textbox(legend,
            "Legend   Rounded: human  |  Square: automated  |  Diamond: decision"
            "  |  Dashed red: exception  |  Dotted grey: notification / async  |  A/B: normal / exception",
            fontname="Arial",fontsize=8.5,color=(0.20,0.25,0.31),align=fitz.TEXT_ALIGN_CENTER,
            overlay=True)
    return page

def _verify_staging(drawio_path,pdf_path,png_paths):
    tree=ET.parse(drawio_path)
    diagrams=tree.getroot().findall("diagram")
    if len(diagrams)!=3:
        raise RuntimeError("The Draw.io master does not contain exactly three pages.")
    all_vertices=[]
    all_edges=[]
    for diagram,group in zip(diagrams,PAGE_GROUPS):
        root=diagram.find(".//root")
        cells=root.findall("mxCell")
        all_vertices.extend(c.get("id") for c in cells if c.get("vertex")=="1")
        all_edges.extend(c for c in cells if c.get("edge")=="1")
        _,page_num,_,ids=group
        _validate_page_routes(page_num,ids)
        edge_pairs={(c.get("source"),c.get("target")) for c in cells if c.get("edge")=="1"}
        label_values={c.get("value","") for c in cells if c.get("vertex")=="1" and
                      c.get("id","").startswith(f"edgeLabel{page_num}_")}
        for source,target,*_ in _edge_specs(page_num,ids):
            if source in rows and (source,target) not in edge_pairs:
                raise RuntimeError(f"Draw.io connector {source} → {target} is missing on page {page_num}.")
            if source.startswith("D") and target in decision_labels(source,rows[source]["next"]):
                expected_label=_visible_edge_label(source,target,decision_labels(source,rows[source]["next"]))
                if expected_label not in label_values:
                    raise RuntimeError(f"Decision label {source} {target} is missing on page {page_num}.")
    expected=set(rows)
    found=[sid for sid in all_vertices if sid in expected]
    if len(found)!=len(expected) or set(found)!=expected:
        missing=sorted(expected-set(found))
        dup=sorted(s for s in expected if found.count(s)>1)
        raise RuntimeError(f"Draw.io step integrity failed. Missing={missing}; duplicates={dup}")
    # Each decision is exactly two outgoing YES/NO branches in the master.
    for d in (sid for sid in rows if sid.startswith("D")):
        if len(extract_targets(rows[d]["next"]))!=2:
            raise RuntimeError(f"Decision {d} does not have exactly two branches.")
    pdf=fitz.open(pdf_path)
    if pdf.page_count!=3:
        raise RuntimeError(f"Expected a 3-page PDF; received {pdf.page_count}.")
    for i,page in enumerate(pdf):
        if len(page.get_images())!=0:
            raise RuntimeError(f"PDF page {i+1} contains raster images; vector output required.")
        if len(page.get_drawings())<50 or len(page.get_text().strip())<300:
            raise RuntimeError(f"PDF page {i+1} is missing vector shapes or selectable text.")
        page_text=page.get_text()
        for sid in PAGE_GROUPS[i][3]:
            if not re.search(rf"\b{sid}\b",page_text):
                raise RuntimeError(f"PDF page {i+1} does not contain selectable step {sid}.")
    if len(png_paths)!=3:
        raise RuntimeError("Expected three PNG exports.")
    Image.MAX_IMAGE_PIXELS=None
    for i,path in enumerate(png_paths):
        img=Image.open(path)
        expected_width=round(pdf[i].rect.width*300/72)
        expected_height=round(pdf[i].rect.height*300/72)
        if img.size!=(expected_width,expected_height):
            raise RuntimeError(f"PNG page {i+1} is not rendered at 300 DPI: {img.size}")
        img.close()
    # Exercise vector rendering at 200% and 400% without using raster source art.
    for scale in (2,4):
        pix=pdf[0].get_pixmap(matrix=fitz.Matrix(scale,scale),clip=fitz.Rect(0,0,500,500),alpha=False)
        if pix.width<900 or pix.height<900:
            raise RuntimeError(f"PDF zoom check at {scale}x did not render as expected.")
    pdf.close()

def generate():
    coverage={}
    for _,page_num,_,ids in PAGE_GROUPS:
        for sid in ids:
            coverage[sid]=coverage.get(sid,0)+1
    if set(coverage)!=set(rows) or any(v!=1 for v in coverage.values()):
        raise RuntimeError("Page allocation must include each blueprint step exactly once.")
    # Every cross-lane route in the source flow must carry a registered H-ID.
    for title,page_num,cols,ids in PAGE_GROUPS:
        for source,target,label,_,_ in _edge_specs(page_num,ids):
            if source not in rows or target not in rows:
                continue
            if rows[source]["lane"]!=rows[target]["lane"] and not label:
                raise RuntimeError(f"Unlabelled cross-lane hand-off: {source} -> {target}")
    stage=tempfile.mkdtemp(prefix=".workflow-stage-",dir=OUT)
    try:
        drawio_path=os.path.join(stage,"online_food_ordering_workflow.drawio")
        pdf_path=os.path.join(stage,"online_food_ordering_workflow.pdf")
        png_paths=[os.path.join(stage,f"page{i}.png") for i in range(1,4)]
        _build_drawio(drawio_path)
        doc=fitz.open()
        for title,page_num,cols,ids in PAGE_GROUPS:
            _draw_pdf_page(doc,title,page_num,cols,ids)
        doc.set_metadata({"title":TITLE,"author":"Business Analysis",
                          "subject":"Online food ordering and delivery workflow","creator":"Editable vector workflow generator"})
        doc.save(pdf_path,garbage=4,deflate=True)
        doc.close()
        check=fitz.open(pdf_path)
        for i,page in enumerate(check):
            pix=page.get_pixmap(dpi=300,alpha=False)
            pix.save(png_paths[i])
        check.close()
        _verify_staging(drawio_path,pdf_path,png_paths)
        targets=[
            (drawio_path,os.path.join(OUT,"online_food_ordering_workflow.drawio")),
            (pdf_path,os.path.join(OUT,"online_food_ordering_workflow.pdf")),
        ]+[(png_paths[i],os.path.join(OUT,f"page{i+1}.png")) for i in range(3)]
        for src,dst in targets:
            os.replace(src,dst)
    finally:
        shutil.rmtree(stage,ignore_errors=True)
    print("Validated and replaced all five workflow deliverables.")

if __name__=="__main__":
    generate()
