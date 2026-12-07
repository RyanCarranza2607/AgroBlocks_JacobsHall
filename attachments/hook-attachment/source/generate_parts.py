from pathlib import Path
import cadquery as cq

ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'generated'
OUT.mkdir(parents=True,exist_ok=True)
CAP_STEP=ROOT/'cad/Fast_cap_V1_3_original.step'
cap=cq.importers.importStep(str(CAP_STEP)).solids().vals()[0]
assert cap.isValid()
capbb=cap.BoundingBox()
assert abs(capbb.xmax-58.66)<.02 and abs(capbb.zmax-38.1)<.02

# Collar wraps the OUTSIDE of the supplied cap's upper rim, without touching
# its internal push-turn lock. Flip this part crown-down to print support-free.
R_OUT=63.0
R_IN=59.01  # 0.35 mm radial clearance over nominal OD 117.32 mm.
Z_BOTTOM=29.1
Z_TOP=43.1
wall=cq.Workplane('XY').circle(R_OUT).circle(R_IN).extrude(Z_TOP-Z_BOTTOM).translate((0,0,Z_BOTTOM))
crown=cq.Workplane('XY').circle(R_OUT).circle(50).extrude(5).translate((0,0,38.1))
bar_x=cq.Workplane('XY').box(108,17,5).translate((0,0,40.6))
bar_y=cq.Workplane('XY').box(17,108,5).translate((0,0,40.6))
boss=cq.Workplane('XY').box(31,22,10.1).translate((0,0,38.05))
collar=wall.union(crown).union(bar_x).union(bar_y).union(boss)
# The hook tongue is a slip fit, then bonded. Retaining pin is for testing;
# glue alone should never be presented as a rated hanging connection.
slot=cq.Workplane('XY').box(24.8,12.6,10.4).translate((0,0,38.3))
collar=collar.cut(slot)
pin_cut=(cq.Workplane('XZ').center(0,38.5).circle(2.15)
         .extrude(32).translate((0,16,0)))
collar=collar.cut(pin_cut)

# Open hook: 24 mm cradle, 28 mm mouth, and 7 mm wire opening.
# The flat profile keeps the print height low.
hook=(cq.Workplane('XZ').center(0,85).circle(25).circle(12)
      .extrude(12).translate((0,6,0)))
mouth=cq.Workplane('XY').box(55,30,28).translate((35.5,0,85))
hook=hook.cut(mouth)
wire=(cq.Workplane('XZ').center(-2,103.5).circle(3.5)
      .extrude(30).translate((0,15,0)))
hook=hook.cut(wire)
# Flat plate profile with 24 x 12 x 10.5 tongue.
stem=(cq.Workplane('XZ').polyline([
 (-12,33.5),(12,33.5),(12,44),(18,48),(16,58),
 (11,69),(-11,69),(-16,58),(-18,48),(-12,44)
]).close().extrude(12).translate((0,6,0)))
hook=hook.union(stem).cut(pin_cut)

# Exact same assembled coordinate system for STEP reference; print versions
# are rotated so each part's broad face is on the bed.
cs=collar.solids().vals();hs=hook.solids().vals()
assert len(cs)==1 and len(hs)==1,(len(cs),len(hs))
collar=cs[0];hook=hs[0]
assert collar.isValid() and hook.isValid()
# Non-interference is required for slip-fit assembly.
cap_overlap=cap.intersect(collar).Volume()
hook_overlap=hook.intersect(collar).Volume()
assert cap_overlap<1.0,(cap_overlap,'cap/collar collision')
assert hook_overlap<1.0,(hook_overlap,'hook/collar collision')

# Print orientation: collar crown faces bed. Hook's 12 mm side lies flat.
collar_print=collar.rotate((0,0,0),(1,0,0),180).translate((68,68,43.1))
hook_print=hook.rotate((0,0,0),(1,0,0),90)
hb=hook_print.BoundingBox()
hook_print=hook_print.translate((165-hb.xmin,68-(hb.ymin+hb.ymax)/2,-hb.zmin))
# 220 mm square plate: collar ~126 diameter at x=63; hook starts at x=160.
plate=cq.Compound.makeCompound([collar_print,hook_print])
pbb=plate.BoundingBox()
assert pbb.xmin>=-.01 and pbb.ymin>=-.01 and pbb.xmax<=220 and pbb.ymax<=220,(pbb.xmax,pbb.ymax)

# Export individually and combined in print orientation.
for name,shape in [
 ('Collar_assembled.step',collar),('Hook_assembled.step',hook),
 ('Collar_print.stl',collar_print),('Hook_print.stl',hook_print),
 ('Collar_and_hook_220mm_plate.stl',plate),
 ('Three_piece_assembly_reference.step',cq.Compound.makeCompound([cap,collar,hook]))
]:
 cq.exporters.export(shape,str(OUT/name),tolerance=.08,angularTolerance=.16)
metrics={
 'cap_volume_mm3':cap.Volume(),'collar_volume_mm3':collar.Volume(),
 'hook_volume_mm3':hook.Volume(),'total_volume_mm3':cap.Volume()+collar.Volume()+hook.Volume(),
 'cap_print_height_mm':capbb.zlen,
 'collar_print_height_mm':collar_print.BoundingBox().zlen,
 'hook_print_height_mm':hook_print.BoundingBox().zlen,
 'plate_bounds_mm':(pbb.xmin,pbb.xmax,pbb.ymin,pbb.ymax,pbb.zmin,pbb.zmax),
 'cap_collar_overlap_mm3':cap_overlap,'hook_collar_overlap_mm3':hook_overlap,
}
(OUT/'measurements.txt').write_text('\n'.join(f'{k}: {v}' for k,v in metrics.items())+'\n')
print(metrics,flush=True)

