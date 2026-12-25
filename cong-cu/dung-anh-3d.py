# Lớp làm đẹp đè lên canh.py: vật liệu có vân, cỏ + lá cây thật, người và xe bo mịn, nắng chiều
import sys,re
src=open('/home/claude/anh3d/canh.py').read()
src=src[:src.index("SPP=int(sys.argv[1])")]
exec(src)
import numpy as np, bmesh
SPP=int(sys.argv[1]);PC=int(sys.argv[2])
_moi=moi
def moi():
    global MESH;MESH={}
    _moi();s=bpy.context.scene;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.03;s.cycles.max_bounces=6
    for o in list(bpy.data.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    w=s.world;nt=w.node_tree;sky=nt.nodes.new('ShaderNodeTexSky')
    for t in('MULTIPLE_SCATTERING','NISHITA'):
        try: sky.sky_type=t;break
        except Exception: pass
    sky.sun_elevation=math.radians(33);sky.sun_rotation=math.radians(NANG);sky.sun_size=math.radians(1.4);sky.sun_intensity=.55
    for a in('air_density','dust_density','aerosol_density'):
        try:setattr(sky,a,1.2)
        except Exception:pass
    nt.links.new(sky.outputs[0],nt.nodes['Background'].inputs[0]);nt.nodes['Background'].inputs[1].default_value=.115
    s.view_settings.exposure=.12
NANG=205
_M=M
def vat(n,fn):
    k=bpy.data.materials.get(n)
    if k:return k
    k=bpy.data.materials.new(n);k.use_nodes=True;fn(k.node_tree,k.node_tree.nodes['Principled BSDF']);return k
def noise(nt,sc,det=6):
    c=nt.nodes.get('tc') or nt.nodes.new('ShaderNodeNewGeometry');c.name='tc'
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;nt.links.new(c.outputs['Position'],n.inputs['Vector']);return n
def ramp(nt,vao,*st):
    r=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(vao,r.inputs[0]);e=r.color_ramp.elements
    e[0].position,e[0].color=st[0][0],(*st[0][1],1);e[1].position,e[1].color=st[-1][0],(*st[-1][1],1)
    for p,c in st[1:-1]:
        x=e.new(p);x.color=(*c,1)
    return r
def bump(nt,b,h,k,d):
    u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=k;u.inputs['Distance'].default_value=d;nt.links.new(h,u.inputs['Height']);nt.links.new(u.outputs[0],b.inputs['Normal'])
def mnhua(nt,b):
    n=noise(nt,.45,8);r=ramp(nt,n.outputs[0],(.3,(.052,.055,.062)),(.7,(.105,.108,.115)));f=noise(nt,150,2);r2=ramp(nt,f.outputs[0],(.35,(.55,.55,.55)),(.72,(1.7,1.7,1.65)))
    m=nt.nodes.new('ShaderNodeMix');m.data_type='RGBA';m.blend_type='MULTIPLY';m.inputs[0].default_value=1;nt.links.new(r.outputs[0],m.inputs[6]);nt.links.new(r2.outputs[0],m.inputs[7]);nt.links.new(m.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.82;bump(nt,b,f.outputs[0],.5,.006)
def mson(nt,b):
    n=noise(nt,38,10);r=ramp(nt,n.outputs[0],(.30,(.30,.30,.30)),(.40,(.86,.86,.83)),(1,(.92,.92,.89)));nt.links.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.7
def mdat(nt,b):
    n=noise(nt,.25,8);r=ramp(nt,n.outputs[0],(.3,(.045,.10,.018)),(.7,(.10,.17,.035)));nt.links.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=1
def mla(c1,c2):
    def f(nt,b):
        o=nt.nodes.new('ShaderNodeNewGeometry');r=ramp(nt,o.outputs['Random Per Island'],(0,c1),(1,c2));nt.links.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55
        t=nt.nodes.new('ShaderNodeBsdfTranslucent');nt.links.new(r.outputs[0],t.inputs[0]);x=nt.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=.35;out=nt.nodes['Material Output'];nt.links.new(b.outputs[0],x.inputs[1]);nt.links.new(t.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],out.inputs[0])
    return f
def mvai(c,k=.35):
    def f(nt,b):
        b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=.9;b.inputs['Sheen Weight'].default_value=.25
        c_=nt.nodes.new('ShaderNodeTexCoord');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=7;n.inputs['Detail'].default_value=3;n.inputs['Distortion'].default_value=1.4;nt.links.new(c_.outputs['Object'],n.inputs['Vector']);bump(nt,b,n.outputs[0],k,.05)
    return f
def mson_xe(c):
    def f(nt,b):
        b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=.28;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.04;b.inputs['Metallic'].default_value=.25
    return f
def mbeton(nt,b):
    n=noise(nt,3,9);r=ramp(nt,n.outputs[0],(.3,(.30,.29,.27)),(.7,(.50,.49,.46)));nt.links.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9
B={'nhua':mnhua,'trang':mson,'co':mdat,'via':mbeton,'la':mla((.035,.11,.015),(.13,.25,.035)),'ngoncO':mla((.06,.15,.02),(.20,.30,.05)),'ao':mvai((.80,.84,.90)),'quan':mvai((.025,.045,.11)),'da':None,
   'xanh':mson_xe((.01,.075,.42)),'do':mson_xe((.55,.012,.015)),'xetrang':mson_xe((.80,.81,.83)),'cam':mson_xe((.85,.13,.01)),'yen':mvai((.012,.012,.014),.1),'trangphang':None}
def M(n):
    if n=='da':
        def f(nt,b):b.inputs['Base Color'].default_value=(.58,.32,.20,1);b.inputs['Roughness'].default_value=.5;b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Scale'].default_value=.02
        return vat('m_da',f)
    if n=='trangphang': return mat('trangphang',(.9,.9,.9),.4)
    if B.get(n): return vat('m_'+n,B[n])
    return _M(n)
# --- cỏ, cây ---
def quads(P,A,Bv,m):   # P gốc, A,B vectơ cạnh -> mảnh tứ giác
    n=len(P);v=np.empty((n*4,3));v[0::4]=P-A;v[1::4]=P+A;v[2::4]=P+A*.25+Bv;v[3::4]=P-A*.25+Bv
    me=bpy.data.meshes.new('q');me.vertices.add(n*4);me.vertices.foreach_set('co',v.ravel());me.loops.add(n*4);me.loops.foreach_set('vertex_index',np.arange(n*4));me.polygons.add(n);me.polygons.foreach_set('loop_start',np.arange(0,n*4,4));me.update();me.materials.append(M(m));return me
def dv(me,x,y,z,k=1,q=0,tilt=0):
    o=bpy.data.objects.new('i',me);bpy.context.collection.objects.link(o);o.location=(x,y,z);o.scale=(k,k,k*(1+tilt));o.rotation_euler=(0,0,q);return o
def tham_co(a,b,cx=0,cy=0,rong=11,mau=None):
    rg=np.random.default_rng(3)
    n=2600;P=np.c_[rg.uniform(-1,1,n),rg.uniform(-1,1,n),np.zeros(n)];q=rg.uniform(0,6.28,n);A=np.c_[np.cos(q),np.sin(q),0*q]*.006;H=np.c_[rg.normal(0,.03,n),rg.normal(0,.03,n),rg.uniform(.05,.14,n)]
    me=quads(P,A,H,'ngoncO')
    for i in np.arange(cx-a/2-rong,cx+a/2+rong,2):
        for j in np.arange(cy-b/2-rong,cy+b/2+rong,2):
            x,y=i+1,j+1
            if abs(x-cx)<a/2+1.45 and abs(y-cy)<b/2+1.45:continue
            dv(me,x,y,.0,1,rg.integers(0,4)*math.pi/2)
def cay(x,y,k=1):
    rg=np.random.default_rng(int(abs(x*31+y*17))%3)
    ky=int(abs(x*31+y*17))%3
    if ('c',ky) not in MESH:
        tam=[(0,0,3.1,1.25)]+[(1.05*math.cos(t)*rg.uniform(.8,1.1),1.05*math.sin(t)*rg.uniform(.8,1.1),rg.uniform(2.3,3.0),rg.uniform(.75,1.0)) for t in np.arange(0,6.2,1.05)]+[(.3,.2,4.0,.85),(-.35,-.2,4.1,.75)]
        P=[]
        for a,b,c,r in tam:
            m=1500;d=rg.normal(size=(m,3));d/=np.linalg.norm(d,axis=1)[:,None];P.append(d*(r*rg.uniform(.55,1.03,m)[:,None])*[1,1,.82]+[a,b,c])
        P=np.concatenate(P);n=len(P);A=rg.normal(size=(n,3));A/=np.linalg.norm(A,axis=1)[:,None];C=rg.normal(size=(n,3));C=np.cross(A,C);C/=np.linalg.norm(C,axis=1)[:,None]
        MESH['c',ky]=quads(P,A*.055,C*.15,'la')
    dv(MESH['c',ky],x,y,0,k*.95,x)
    ong((x,y,0),(x+.05,y,2.4*k),.13*k,'go',None,.07*k)
    for t in range(4): ong((x,y,1.6*k),(x+.8*k*math.cos(t*1.6+x),y+.8*k*math.sin(t*1.6+x),2.7*k),.05*k,'go',None,.02)
def san(a,b,cx=0,cy=0):
    hop(cx,cy,-.05,a,b,.1,'nhua');hop(cx,cy,-.3,400,400,.6-.02,'co').location.z=-.31
    # bó vỉa sơn đỏ trắng
    for s in(-1,1):
        for L,ngang in((a,True),(b,False)):
            n=int(round(L/1.0));d=L/n
            for i in range(n):
                t=-L/2+d*(i+.5);m='do' if i%2 else 'trangphang'
                if ngang:hop(cx+t,cy+s*(b/2+.1),.03,d-.015,.2,.2,m,None,.02,seg=2)
                else:hop(cx+s*(a/2+.1),cy+t,.03,.2,d-.015,.2,m,None,.02,seg=2)
    tham_co(a,b,cx,cy)
def nen(xs,ys):
    import random;random.seed(4)
    for h in(0,4.5):
        for i in range(12): cay(xs[0]-3+(xs[1]-xs[0]+6)*i/11+random.uniform(-1,1)+h/3,ys+1+h+random.uniform(-1.2,1.2),random.uniform(1.0,1.45))
    # hàng rào thấp
    for i in range(int((xs[1]-xs[0])/2)+3):
        x=xs[0]-2+i*2;ong((x,ys-1.4,0),(x,ys-1.4,.95),.035,'trangphang')
    for z in(.45,.9):ong((xs[0]-2,ys-1.4,z),(xs[1]+4,ys-1.4,z),.025,'trangphang')
# --- khối bo mịn: gộp nhiều khối rồi dựng lại lưới ---
def gop(ds,m,cha,vox=.014,mem=10):
    dg=bpy.context.evaluated_depsgraph_get();b=bmesh.new()
    for o in ds:
        bpy.context.view_layer.update();dg.update();e=o.evaluated_get(dg);me=e.to_mesh();t=me.copy();t.transform(o.matrix_basis);b.from_mesh(t);bpy.data.meshes.remove(t)
    me=bpy.data.meshes.new('g');b.to_mesh(me);b.free()
    for o in ds:bpy.data.objects.remove(o)
    o=bpy.data.objects.new('g',me);bpy.context.collection.objects.link(o);me.materials.clear();me.materials.append(M(m))
    r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=vox;r.use_smooth_shade=True
    s=o.modifiers.new('s','SMOOTH');s.factor=.5;s.iterations=mem
    for p in me.polygons:p.material_index=0
    o.parent=cha;return o
def bat(fn):
    tr=set(bpy.data.objects);fn();return [o for o in bpy.data.objects if o not in tr]
def nguoi(g,ngoi=True,ao='ao'):
    def aof():
        ong((-.12,0,.90),(-.09,0,1.08),.135,ao,None,.145);ong((-.09,0,1.08),(-.02,0,1.27),.145,ao,None,.12)
        for s in(-1,1):
            cau(-.10,s*.06,.90,.12,ao);ong((-.03,s*.05,1.28),(-.02,s*.185,1.26),.075,ao,None,.07)
            ong((-.02,s*.19,1.255),(.15,s*.275,1.07),.068,ao,None,.056);ong((.15,s*.275,1.07),(.30,s*.275,1.045),.055,ao,None,.044)
        ong((-.01,0,1.30),(.0,0,1.36),.075,ao,None,.062)
    gop(bat(aof),ao,g,.012,9)
    def qu():
        cau(-.13,0,.86,.135,'quan',None,(1.05,1.15,.85))
        for s in(-1,1):
            ong((-.10,s*.085,.85),(.26,s*.165,.775),.095,'quan',None,.070);ong((.26,s*.165,.775),(.13,s*.175,.36),.068,'quan',None,.052)
    gop(bat(qu),'quan',g,.012,8)
    def dau():
        ong((.0,0,1.34),(.015,0,1.44),.052,'da');cau(.03,0,1.53,.098,'da',None,(1,.86,1.15));cau(.125,0,1.515,.018,'da',None,(1,.8,1.3))
    gop(bat(dau),'da',g,.008,5)
    for s in(-1,1):
        def tay():
            ong((.29,s*.275,1.045),(.41,s*.275,1.035),.036,'da',None,.030);cau(.435,s*.275,1.04,.040,'da',None,(1.1,1.15,.9));ong((.45,s*.25,1.045),(.45,s*.31,1.045),.024,'da')
        gop(bat(tay),'da',g,.007,4)
        def giay():
            ong((.12,s*.175,.31),(.27,s*.18,.285),.05,'ao',None,.045);ong((.12,s*.175,.33),(.125,s*.175,.38),.045,'ao')
        gop(bat(giay),'trangphang',g,.008,4);hop(.19,s*.178,.243,.27,.095,.028,'den',g,.012)
    mu(g)
def mu(g):
    # mũ 3/4 có kính
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.150,segments=64,ring_count=40,location=(0,0,0));o=bpy.context.object;me=o.data;b=bmesh.new();b.from_mesh(me)
    bmesh.ops.delete(b,geom=[v for v in b.verts if v.co.z<-.095 or (v.co.x>.045 and v.co.z<.035)],context='VERTS');b.to_mesh(me);b.free()
    o.scale=(1.08,.95,1.02);o.location=(.01,0,1.565);dat(o,'cam',g,True);t=o.modifiers.new('t','SOLIDIFY');t.thickness=.016;t=o.modifiers.new('u','SUBSURF');t.levels=t.render_levels=1
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.158,segments=64,ring_count=40);o=bpy.context.object;me=o.data;b=bmesh.new();b.from_mesh(me)
    bmesh.ops.delete(b,geom=[v for v in b.verts if v.co.x<.055 or v.co.z>.055 or v.co.z<-.085],context='VERTS');b.to_mesh(me);b.free();o.scale=(1.10,.97,1.02);o.location=(.012,0,1.565);dat(o,'kinh',g,True)
    xuyen(.01,0,1.60,.1505,.006,'trangphang',g,(0,0,0)).scale=(1.08,.95,1)
def xemay(x,y,huong,nghieng=0,ng=True,ao='ao',z=0,lai=0):
    g=day('xe')
    for wx in(-.62,.62):
        xuyen(wx,0,.285,.245,.042,'den',g);xuyen(wx,0,.285,.206,.013,'bac',g);ong((wx,-.055,.285),(wx,.055,.285),.045,'bac',g)
        for i in range(36): xuyen(wx+.285*math.cos(i*math.pi/18),0,.285+.285*math.sin(i*math.pi/18),.0001,.0001,'den',g) if 0 else None
        for i in range(18):
            a=i*math.pi/9;ong((wx+.04*math.cos(a+.5),(-1)**i*.03,.285+.04*math.sin(a+.5)),(wx+.205*math.cos(a),0,.285+.205*math.sin(a)),.0028,'bac',g)
        bpy.ops.mesh.primitive_cylinder_add(radius=.10,depth=.006,location=(wx,.062,.285),rotation=(math.pi/2,0,0),vertices=48);dat(bpy.context.object,'bac',g)
    for s in(-1,1):
        ong((.62,s*.075,.285),(.53,s*.075,.55),.025,'bac',g);ong((.53,s*.075,.55),(.42,s*.06,.86),.018,'bac',g)
        ong((-.62,s*.105,.30),(-.48,s*.12,.60),.018,'bac',g)
        for i in range(8): xuyen(-.60+.12*i/8,s*(.106+.0015*i),.34+.24*i/8,.026,.006,'do',g,(0,.47,0))
    # chắn bùn trước
    pts=[(.62+.315*math.cos(a),.285+.315*math.sin(a)) for a in np.linspace(.35,2.5,16)]+[(.62+.298*math.cos(a),.285+.298*math.sin(a)) for a in np.linspace(2.5,.35,16)]
    khoi(pts,.115,'xanh',g,.006)
    def yem():
        khoi([(.42,1.00),(.53,.86),(.50,.62),(.36,.40),(.22,.34),(.24,.42),(.36,.62),(.38,.95)],.12,'xanh',None,.02)
        for s in(-1,1):
            o=khoi([(.40,.94),(.47,.84),(.44,.60),(.32,.38),(.16,.33),(.20,.46),(.33,.64),(.36,.92)],.05,'xanh',None,.015);o.location.y=s*.12;o.rotation_euler=(0,0,s*-.16)
    gop(bat(yem),'xanh',g,.009,6)
    def than():
        khoi([(.36,.56),(.20,.44),(.00,.50),(-.18,.62),(-.55,.70),(-.80,.81),(-.86,.80),(-.80,.72),(-.52,.55),(-.22,.42),(.10,.32),(.30,.42)],.13,'xanh',None,.02)
        for s in(-1,1):
            o=khoi([(-.12,.62),(-.5,.70),(-.82,.80),(-.78,.73),(-.46,.56),(-.20,.46)],.05,'xanh',None,.015);o.location.y=s*.085
    gop(bat(than),'xanh',g,.009,6)
    for s in(-1,1):
        o=khoi([(-.22,.60),(-.70,.745),(-.55,.655),(-.26,.55)],.006,'trangphang',g,0);o.location.y=s*.118
        o=khoi([(.34,.66),(.42,.82),(.40,.66),(.30,.50)],.006,'trangphang',g,0);o.location=(0,s*.150,0);o.rotation_euler=(0,0,s*-.16)
    def ye():
        khoi([(.0,.665),(-.06,.725),(-.22,.765),(-.42,.775),(-.52,.815),(-.80,.86),(-.86,.84),(-.80,.79),(-.45,.70),(-.1,.63)],.20,'den',None,.03)
    gop(bat(ye),'yen',g,.01,8)
    # máy, ống xả, để chân
    def may_():
        hop(-.02,0,.34,.26,.17,.15,'xam',None,.03);bpy.ops.mesh.primitive_cylinder_add(radius=.095,depth=.25,location=(-.08,0,.32),rotation=(math.pi/2,0,0));dat(bpy.context.object,'xam');ong((.04,0,.36),(.26,0,.39),.058,'xam')
    gop(bat(may_),'xam',g,.008,3)
    for i in range(6): hop(.12+i*.022,0,.375+i*.003,.006,.15,.13,'bac',g)
    ong((.24,-.05,.33),(.05,-.13,.215),.016,'bac',g);ong((.05,-.13,.215),(-.35,-.145,.24),.018,'bac',g);ong((-.35,-.15,.24),(-.82,-.155,.36),.045,'xam',g,.048);ong((-.40,-.198,.262),(-.74,-.204,.345),.010,'bac',g)
    ong((.16,-.21,.235),(.16,.21,.235),.013,'den',g);hop(-.35,.11,.30,.56,.03,.07,'xam',g,.02)
    for s in(-1,1): hop(.16,s*.20,.24,.06,.10,.022,'den',g,.008)
    # đuôi, đèn, biển số trống
    def du(): cau(-.87,0,.775,.06,'den_do',None,(.6,1.25,.7))
    gop(bat(du),'den_do',g,.007,2);hop(-.92,0,.62,.012,.19,.14,'trangphang',g,.004,(0,-.35,0));khoi([(-.84,.74),(-.93,.55),(-.96,.46),(-.93,.46),(-.90,.56),(-.80,.72)],.10,'den',g,.008)
    ong((-.45,-.10,.83),(-.88,-.10,.875),.011,'bac',g);ong((-.45,.10,.83),(-.88,.10,.875),.011,'bac',g);ong((-.88,-.10,.875),(-.88,.10,.875),.011,'bac',g)
    # tay lái
    def dl():
        cau(.445,0,1.02,.10,'xanh',None,(.85,1.3,.75));ong((.44,-.17,1.02),(.44,.17,1.02),.034,'xanh')
    gop(bat(dl),'xanh',g,.009,5);cau(.512,0,1.015,.062,'bac',g,(.5,1.35,.85));cau(.524,0,1.015,.054,'trangphang',g,(.5,1.35,.8))
    for s in(-1,1):
        ong((.44,s*.16,1.03),(.45,s*.33,1.045),.012,'bac',g);ong((.45,s*.235,1.045),(.452,s*.345,1.045),.019,'den',g);ong((.49,s*.17,1.03),(.505,s*.32,1.03),.0055,'bac',g)
        ong((.44,s*.17,1.05),(.42,s*.27,1.20),.0055,'den',g);cau(.415,s*.285,1.235,.052,'den',g,(.28,1.15,.72));cau(.404,s*.285,1.235,.046,'bac',g,(.2,1.15,.72));cau(.50,s*.145,1.0,.024,'cam',g)
    if ng:nguoi(g,ao=ao)
    g.location=(x,y,z);g.rotation_euler=(nghieng,0,huong);return g
def trong(px,pz,poly):
    n=len(poly);r=np.zeros(len(px),bool);k=n-1
    for i in range(n):
        xi,zi=poly[i];xj,zj=poly[k]
        c=((zi>pz)!=(zj>pz));
        with np.errstate(divide='ignore',invalid='ignore'): r^=c&(px<(xj-xi)*(pz-zi)/((zj-zi) or 1e-9)+xi)
        k=i
    return r
def oto(x,y,huong,m='xetrang',z=0,doc=0,bien=True):
    g=day('oto')
    def th():
        khoi([(-2.02,.34),(-2.10,.60),(-2.06,.88),(-1.98,1.0),(-1.55,1.06),(.95,1.02),(1.55,.96),(1.93,.82),(2.08,.62),(2.05,.34),(1.9,.24),(-1.85,.24)],1.72,m,None,.09)
        khoi([(-1.98,.96),(-1.72,1.28),(-1.42,1.47),(-.9,1.53),(-.2,1.525),(.18,1.45),(.62,1.20),(1.08,.96)],1.50,m,None,.09)
        for s in(-1,1):
            for wx in(-1.27,1.29): bpy.ops.mesh.primitive_cylinder_add(radius=.43,depth=.10,location=(wx,s*.845,.36),rotation=(math.pi/2,0,0),vertices=64);dat(bpy.context.object,m)
    o=gop(bat(th),m,None,.013,14)
    b=[]
    for s in(-1,1):
        for wx in(-1.27,1.29):
            bpy.ops.mesh.primitive_cylinder_add(radius=.365,depth=.42,location=(wx,s*.80,.32),rotation=(math.pi/2,0,0),vertices=72);c=bpy.context.object;b.append(c)
            q=o.modifiers.new('b','BOOLEAN');q.object=c;q.operation='DIFFERENCE'
            try:q.solver='EXACT'
            except Exception:pass
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o)
    for c in b:bpy.data.objects.remove(c)
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<.225],context='VERTS');bm.to_mesh(me);bm.free()
    nv=len(me.vertices);co=np.empty(nv*3);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    nf=len(me.polygons);C=np.empty(nf*3);me.polygons.foreach_get('center',C);C=C.reshape(-1,3);N=np.empty(nf*3);me.polygons.foreach_get('normal',N);N=N.reshape(-1,3)
    X,Y,Z=C.T;K=np.zeros(nf,int);ay=abs(Y)
    hong=(abs(N[:,1])>.55)&(ay>.6)
    for i,p in enumerate(([(-1.70,1.06),(-1.50,1.33),(-1.33,1.42),(-1.18,1.44),(-1.18,1.07)],[(-1.10,1.07),(-1.10,1.45),(-.42,1.465),(-.42,1.065)],[(-.34,1.065),(-.34,1.465),(-.12,1.46),(.14,1.38),(.56,1.13),(.62,1.06)])): K[hong&trong(X,Z,p)]=1
    K[(N[:,0]>.25)&(X>.2)&(X<1.0)&(Z>1.03)&(Z<1.43)&(ay<.66)]=1
    K[(N[:,0]<-.35)&(X<-1.4)&(Z>1.06)&(Z<1.40)&(ay<.62)]=1
    for x0 in(-1.14,-.38,.66): K[hong&(abs(X-x0)<.0075)&(Z>.33)&(Z<1.05)&(K==0)]=2
    K[hong&(abs(Z-.335)<.007)&(X>-.8)&(X<.8)]=2
    K[(Z<.29)]=2
    K[(X>1.80)&(Z>.655)&(Z<.80)&(ay>.42)&(N[:,2]<.85)]=3
    K[(X<-1.93)&(Z>.74)&(Z<.94)&(ay>.48)]=4
    K[(X>1.95)&(Z>.44)&(Z<.60)&(ay<.52)]=2;K[(X>1.95)&(Z>.33)&(Z<.41)&(ay<.66)]=2
    hoc=(((X+1.27)**2+(Z-.32)**2)<.372**2)|(((X-1.29)**2+(Z-.32)**2)<.372**2);K[hoc&(ay<.905)&(abs(N[:,1])<.8)|(hoc&(ay<.62))]=2
    f=1-.13*(abs(co[:,0])/2.1)**4;t=np.clip((co[:,2]-.95)/.6,0,1);co[:,1]*=f*(1-.17*t);
    me.vertices.foreach_set('co',co.ravel());me.materials.clear()
    for q in(m,'kinh','den','bac','den_do'):me.materials.append(M(q))
    me.polygons.foreach_set('material_index',K);me.polygons.foreach_set('use_smooth',np.ones(nf,bool));me.update()
    o=bpy.data.objects.new('than',me);bpy.context.collection.objects.link(o);o.parent=g
    for s in(-1,1):
        for wx in(-1.27,1.29):
            xuyen(wx,s*.735,.325,.232,.093,'den',g).scale=(1,1,1)
            bpy.ops.mesh.primitive_cylinder_add(radius=.215,depth=.13,location=(wx,s*.735,.325),rotation=(math.pi/2,0,0),vertices=64);dat(bpy.context.object,'den',g)
            xuyen(wx,s*.812,.325,.198,.013,'bac',g);cau(wx,s*.81,.325,.038,'bac',g,(1,.5,1))
            for i in range(5):
                a=i*2*math.pi/5+.3
                for d in(-.13,.13): ong((wx+.03*math.cos(a),s*.812,.325+.03*math.sin(a)),(wx+.195*math.cos(a+d),s*.812,.325+.195*math.sin(a+d)),.013,'bac',g)
        def gu(): cau(.70,s*.87,1.09,.085,m,None,(.75,1.15,.72));ong((.72,s*.76,1.05),(.71,s*.84,1.07),.02,m)
        gop(bat(gu),m,g,.01,4)
        for hx in(-1.0,-.22): hop(hx,s*.852,.93,.17,.022,.028,'xetrang',g,.01)
    hop(2.045,0,.52,.012,.44,.10,'trangphang',g,.004);hop(-2.075,0,.60,.012,.44,.10,'trangphang',g,.004)
    ong((-1.05,-.5,1.525),(-1.05,.5,1.525),.012,'den',g)
    if bien:
        hop(-.45,0,1.63,.17,.86,.20,'xanh',g,.035);chu('TẬP LÁI',-.36,0,1.63,.17,'trangphang',(math.pi/2,0,math.pi/2),g);chu('TẬP LÁI',-.54,0,1.63,.17,'trangphang',(math.pi/2,0,-math.pi/2),g)
    g.location=(x,y,z);g.rotation_euler=(0,doc,huong);return g
def dodac():
    def mban(nt,b):
        n=noise(nt,.9,8);n.inputs['Distortion'].default_value=2.2
        mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.35,5,1);nt.links.new(nt.nodes['tc'].outputs['Position'],mp.inputs[0]);nt.links.new(mp.outputs[0],n.inputs['Vector'])
        r=ramp(nt,n.outputs[0],(.3,(.30,.16,.075)),(.7,(.52,.32,.17)));nt.links.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42
    o=hop(0,4,-.05,40,26,.1,'go');o.data.materials.clear();o.data.materials.append(vat('ban',mban))
    g=day();mu(g);g.scale=(6.6,)*3;g.location=(-1.9,.55,-9.62);g.rotation_euler=(0,0,math.radians(-48))
    g=day();hop(0,0,.03,1.72,1.08,.035,'trangphang',g,.012);hop(0,.44,.0495,1.70,.16,.004,'xanh',g);hop(-.56,.05,.052,.27,.22,.012,'vang',g,.02)
    for a,b in((.27,.008),(.008,.22)):hop(-.56,.05,.0595,a,b,.003,'den',g)
    for i,w in enumerate((.85,.62,.75)):hop(.20+(w-.85)/2,.16-.17*i,.05,w,.055,.004,'xam',g)
    g.location=(1.35,-1.25,0);g.rotation_euler=(0,0,math.radians(11))
    for x,y,r in((1.25,1.35,-24),(2.35,1.0,-17)):
        g=day()
        def gi():
            khoi([(-.70,.08),(.62,.08),(.78,.14),(.78,.26),(.55,.36),(.22,.44),(-.02,.62),(-.12,.74),(-.62,.76),(-.72,.5)],.42,'ao',None,.12)
        q=gop(bat(gi),'ao',g,.022,14)
        hop(.02,0,.055,1.52,.50,.11,'trangphang',g,.05);cau(-.36,0,.735,.2,'den',g,(1.05,.66,.18))
        for k in range(5): hop(.02+k*.095,0,.625-k*.05,.035,.26,.03,'xanh',g,.012,(0,.5,0))
        for s in(-1,1):
            k=khoi([(-.35,.22),(-.05,.50),(.05,.46),(-.2,.2)],.012,'xanh',g,0);k.location.y=s*.222
        g.location=(x,y,0);g.rotation_euler=(0,0,math.radians(r))
    ong((-.45,-1.95,.06),(.45,-2.2,.06),.055,'xanh');ong((.45,-2.2,.06),(.62,-2.247,.06),.05,'bac',None,.012);ong((-.35,-1.965,.115),(-.05,-2.05,.115),.012,'bac')
    def mn(nt,b):b.inputs['Base Color'].default_value=(.75,.90,.98,1);b.inputs['Transmission Weight'].default_value=.92;b.inputs['Roughness'].default_value=.04;b.inputs['IOR'].default_value=1.33
    vat('m_nuoc',mn);B['nuoc']=mn
    pr=[(0,0),(.30,0),(.33,.05),(.33,.45),(.30,.55),(.33,.65),(.33,1.15),(.27,1.38),(.13,1.55),(.13,1.68),(0,1.68)]
    me=bpy.data.meshes.new('c');b=bmesh.new();vs=[b.verts.new((r,0,z)) for r,z in pr];es=[b.edges.new((vs[i],vs[i+1])) for i in range(len(vs)-1)];bmesh.ops.spin(b,geom=vs+es,cent=(0,0,0),axis=(0,0,1),angle=2*math.pi,steps=48);bmesh.ops.remove_doubles(b,verts=b.verts,dist=.001);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free()
    c=bpy.data.objects.new('c',me);bpy.context.collection.objects.link(c);c.location=(3.75,.9,0);dat(c,'nuoc',None,True);u=c.modifiers.new('s','SUBSURF');u.levels=u.render_levels=2
    bpy.ops.mesh.primitive_cylinder_add(radius=.155,depth=.17,location=(3.75,.9,1.70),vertices=40);dat(bpy.context.object,'xanh')
    may((1.1,-6.6,4.9),(.75,-.2,.45),41,9)

_canh=src[src.index('def canh(n):'):]
_canh=_canh.replace("may((6.6,-9.6,5.0),(.35,-.5,.35),35)","coc(0,3.7);may((7.3,-8.2,4.1),(.95,-.55,.35),35,6)")
_canh=re.sub(r"    if n=='mangtheo':.*?(?=    s=bpy.context.scene;s.render.image)","    if n=='mangtheo': dodac()\n",_canh,flags=re.S)
_canh=_canh.replace("hop(0,0,-.3,400,400,.3,'co');hop(-12,0,-.05,12,4.6,.1,'nhua');dai=15","hop(0,0,-.31,400,400,.6,'co');tham_co(40,3.4,8,0,9);hop(-12,0,-.05,12,4.6,.1,'nhua');dai=15")
_canh=_canh.replace("chu('DỪNG',vx+.04,2.75,3.15,.23,'trang'","chu('DỪNG',vx+.04,2.75,3.15,.23,'trangphang'")
_canh=_canh.replace("may((-6.8,-6.6,6.4),(.2,2.9,.3),32)","may((-5.4,-5.6,7.6),(.15,3.5,.1),35)")
_canh=_canh.replace("may((-5.6,-8.0,5.6),(.3,.8,.2),33)","may((-4.8,-6.8,6.4),(.2,1.0,.1),35)")
_canh=_canh.replace("vach(s*Rd/2,2.4+Ld/2,.12,Ld)","vach(s*Rd/2,2.4+Ld/2,.12,Ld-.12)").replace("vach(s*Lg/2,.9+Rg/2,.12,Rg)","vach(s*Lg/2,.9+Rg/2,.12,Rg-.12)")
exec(_canh)
if __name__=='__main__':
    for n in sys.argv[3:]:
        canh(n)
