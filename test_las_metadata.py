#!/usr/bin/env python3
"""测试 LAS 元数据读取功能"""

import subprocess
import re
import sys

def test_las_metadata(las_file):
    """测试读取 LAS 文件元数据"""
    print(f"测试文件: {las_file}\n")
    print("=" * 60)

    try:
        # 执行 lasinfo
        result = subprocess.run(
            ['lasinfo', las_file],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True,
            timeout=10
        )

        if result.returncode != 0:
            print(f"❌ lasinfo 返回错误码: {result.returncode}")
            print(f"错误信息: {result.stderr}")
            return False

        output = result.stdout
        print("✅ lasinfo 执行成功\n")

        # 测试各个正则表达式
        tests = [
            ('点数量', r'Number of Point Records:\s+(\d+)'),
            ('版本', r'Version:\s+([\d.]+)'),
            ('Min XYZ', r'Min X Y Z:\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)'),
            ('Max XYZ', r'Max X Y Z:\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)'),
            ('Offset XYZ', r'Offset X Y Z:\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)'),
            ('Scale', r'Scale Factor X Y Z:\s+([\d.e-]+)\s+([\d.e-]+)\s+([\d.e-]+)'),
        ]

        metadata = {}
        for name, pattern in tests:
            match = re.search(pattern, output, re.IGNORECASE)
            if match:
                print(f"✅ {name:15s}: {match.groups()}")
                if name == '点数量':
                    metadata['point_count'] = int(match.group(1))
                elif name == '版本':
                    metadata['version'] = match.group(1)
                elif name == 'Offset XYZ':
                    metadata['offset_x'] = float(match.group(1))
                    metadata['offset_y'] = float(match.group(2))
                    metadata['offset_z'] = float(match.group(3))
                elif name == 'Min XYZ':
                    metadata['min_x'] = float(match.group(1))
                    metadata['min_y'] = float(match.group(2))
                    metadata['min_z'] = float(match.group(3))
                elif name == 'Max XYZ':
                    metadata['max_x'] = float(match.group(1))
                    metadata['max_y'] = float(match.group(2))
                    metadata['max_z'] = float(match.group(3))
                elif name == 'Scale':
                    metadata['scale_x'] = float(match.group(1))
                    metadata['scale_y'] = float(match.group(2))
                    metadata['scale_z'] = float(match.group(3))
            else:
                print(f"❌ {name:15s}: 未匹配")

        print("\n" + "=" * 60)
        print("解析结果:")
        print("=" * 60)
        for key, value in metadata.items():
            print(f"{key:15s}: {value}")

        return len(metadata) > 0

    except subprocess.TimeoutExpired:
        print("❌ 执行超时")
        return False
    except Exception as e:
        print(f"❌ 发生错误: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    # 测试文件
    test_files = [
        '/home/luo/libLAS/test/data/1.2-with-color.las',
        '/home/luo/libLAS/test/data/srs_utm17.las',
    ]

    if len(sys.argv) > 1:
        test_files = sys.argv[1:]

    for las_file in test_files:
        print("\n" + "🔍" * 30)
        success = test_las_metadata(las_file)
        if success:
            print("\n✅ 测试通过")
        else:
            print("\n❌ 测试失败")
        print("🔍" * 30 + "\n")
