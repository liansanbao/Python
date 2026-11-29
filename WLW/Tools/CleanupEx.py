# _*_ coding: utf-8 _*_
# @File : CleanupEx.py
# @desc : 清理应用运行过程中生成的临时图表文件，避免目录无限增长
import os
import time

from WLW.Tools.LoggingEx import logger

# 模板/固定资源，不能被当作临时文件清掉
_PROTECTED = {
    'platefund_nodata.html',
    'platefund_nodata.png',
    'echarts.min.js',
}


def cleanupGeneratedFiles(app_dir: str, days: int = 30) -> int:
    """删除 app_dir 下 chart/*.html、PNG/*.png 中超过 days 天的文件。
    PDF 属于用户导出成果，不在此处清理。
    返回删除的文件数量。
    """
    removed = 0
    cutoff = time.time() - days * 24 * 60 * 60

    for sub_dir, suffixes in (('chart', ('.html',)), ('PNG', ('.png',))):
        target = os.path.join(app_dir, sub_dir)
        if not os.path.isdir(target):
            continue
        for name in os.listdir(target):
            if name.lower() in _PROTECTED:
                continue
            if not name.lower().endswith(suffixes):
                continue
            path = os.path.join(target, name)
            try:
                if os.path.isfile(path) and os.path.getmtime(path) < cutoff:
                    os.remove(path)
                    removed += 1
            except OSError as ex:
                logger.warning(f'清理临时文件失败: {path}，{ex}')

    if removed:
        logger.info(f'已清理 {days} 天前的图表临时文件 {removed} 个')
    return removed
