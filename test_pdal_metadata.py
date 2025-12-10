#!/usr/bin/env python3
"""测试使用 pdal 读取 LAS 元数据"""

import subprocess
import json
import sys

def test_pdal_metadata(las_file):
    """测试使用 pdal 读取 LAS 文件元数据"""
    print(f"测试文件: {las_file}\n")
    print("=" * 80)

    try:
        # 执行 pdal
        result = subprocess.run(
            ['pdal', 'info', '--metadata', las_file],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True,
            timeout=30
        )

        if result.returncode != 0:
            print(f"❌ pdal 返回错误码: {result.returncode}")
            print(f"错误信息: {result.stderr}")
            return False

        print("✅ pdal 执行成功\n")

        # 解析 JSON 输出
        data = json.loads(result.stdout)

        print("📦 JSON 结构:")
        print(f"  - 顶层键: {list(data.keys())}")

        if 'metadata' in data:
            meta = data['metadata']
            print(f"  - metadata 键: {list(meta.keys())[:20]}...")  # 只显示前20个
            print()

            # 提取并显示关键信息
            print("=" * 80)
            print("📊 提取的元数据:")
            print("=" * 80)

            fields = [
                ('点数量', 'count'),
                ('LAS版本', lambda m: f"{m.get('major_version', '?')}.{m.get('minor_version', '?')}"),
                ('生成软件', 'software_id'),
                ('系统', 'system_id'),
                ('Offset X', 'offset_x'),
                ('Offset Y', 'offset_y'),
                ('Offset Z', 'offset_z'),
                ('Scale X', 'scale_x'),
                ('Scale Y', 'scale_y'),
                ('Scale Z', 'scale_z'),
                ('Min X', 'minx'),
                ('Min Y', 'miny'),
                ('Min Z', 'minz'),
                ('Max X', 'maxx'),
                ('Max Y', 'maxy'),
                ('Max Z', 'maxz'),
            ]

            for label, key in fields:
                if callable(key):
                    value = key(meta)
                    print(f"{label:15s}: {value}")
                elif key in meta:
                    value = meta[key]
                    if isinstance(value, float):
                        print(f"{label:15s}: {value:.12f}")
                    else:
                        print(f"{label:15s}: {value}")
                else:
                    print(f"{label:15s}: (未找到)")

            print()
            print("=" * 80)
            print("✅ 测试通过! 成功读取 LAS 元数据")
            print("=" * 80)
            return True
        else:
            print("❌ JSON 中没有 'metadata' 键")
            return False

    except subprocess.TimeoutExpired:
        print("❌ 执行超时")
        return False
    except json.JSONDecodeError as e:
        print(f"❌ JSON 解析失败: {e}")
        print(f"\n原始输出:\n{result.stdout[:500]}")
        return False
    except Exception as e:
        print(f"❌ 发生错误: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法: python3 test_pdal_metadata.py <las_file>")
        print("\n示例:")
        print("  python3 test_pdal_metadata.py /path/to/file.las")
        sys.exit(1)

    las_file = sys.argv[1]
    success = test_pdal_metadata(las_file)

    sys.exit(0 if success else 1)
