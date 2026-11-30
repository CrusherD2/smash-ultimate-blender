from pathlib import Path

fixture = Path(__file__).with_name('test_addon_registration_blender.py')
exec(compile(fixture.read_text(encoding='utf-8').split('addon_utils.disable(MODULE')[0], str(fixture), 'exec'))

core = importlib.import_module(MODULE + '.source.doctor.core')
assert bpy.types.Panel.bl_rna_get_subclass_py('SUB_PT_ultimate_smash_camera') is None
assert not hasattr(bpy.types, 'SUB_OT_setup_smash_camera')

camera_data = bpy.data.cameras.new('Doctor camera')
camera = bpy.data.objects.new('Doctor camera', camera_data)
bpy.context.scene.collection.objects.link(camera)
bpy.context.view_layer.objects.active = camera


def findings(scope=core.SCOPE_ANIM):
    return core.run_checks(bpy.context, (scope,), only_check_ids={'camera_sensor_size'})


results = findings()
assert len(results) == 1, results
result = results[0]
assert result.severity == core.ERROR and result.blocking
assert result.fixable and not result.fix_is_safe
assert 'not 45 mm' in result.message
assert 'Making this change will make the camera match what you will see in game' in result.detail
assert not findings(core.SCOPE_MODEL)
from types import SimpleNamespace
ui = importlib.import_module(MODULE + '.source.doctor.ui')
state = bpy.context.scene.sub_doctor
reporter = SimpleNamespace(report=lambda level, message: None)
for run_before in (True, False):
    for block_errors in (True, False):
        state.run_before_export = run_before
        state.block_on_errors = block_errors
        assert not ui.preflight(bpy.context, reporter, 'ANIM', actions=[])
state.run_before_export = True
state.block_on_errors = True
lens = camera_data.lens
height = camera_data.sensor_height
ok, message = core.run_fix(bpy.context, result)
assert ok, message
assert camera_data.sensor_width == 45.0
assert camera_data.lens == lens and camera_data.sensor_height == height
assert not findings()
assert ui.preflight(bpy.context, reporter, 'ANIM', actions=[])

camera_data.sensor_width = 36.0
bpy.ops.object.armature_add()
assert not findings(), 'An armature export must not inspect another camera'
bpy.context.view_layer.objects.active = None
assert not findings()

bpy.context.view_layer.objects.active = camera
bpy.data.objects.remove(camera, do_unlink=True)
ok, message = core.run_fix(bpy.context, result)
assert not ok and 'no longer' in message
print('DOCTOR CAMERA SENSOR SIZE PASSED')
profile.cleanup()
