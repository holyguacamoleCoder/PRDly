import { nextTick, onMounted, onUnmounted } from 'vue'

/**
 * 自动调整 textarea 高度的 composable
 */
export function useAutoResizeTextarea() {
  const textareaRefs = new Map<number | string, HTMLTextAreaElement>()

  // 自动调整 textarea 高度
  const autoResizeTextarea = (textarea: HTMLTextAreaElement) => {
    if (!textarea) return
    
    // 重置高度以获取正确的 scrollHeight
    textarea.style.height = 'auto'
    // 设置新高度，最小为 2 行的高度
    const lineHeight = parseInt(getComputedStyle(textarea).lineHeight) || 20
    const minHeight = lineHeight * 2 + parseInt(getComputedStyle(textarea).paddingTop) + parseInt(getComputedStyle(textarea).paddingBottom) || 20
    textarea.style.height = `${Math.max(textarea.scrollHeight, minHeight)}px`
  }

  // 设置 textarea ref
  const setTextareaRef = (el: HTMLTextAreaElement | null, key: number | string) => {
    if (el) {
      textareaRefs.set(key, el)
      // 初始化时调整高度
      nextTick(() => {
        autoResizeTextarea(el)
      })
    } else {
      textareaRefs.delete(key)
    }
  }

  // 处理 input 事件
  const handleTextareaInput = (e: Event) => {
    const textarea = e.target as HTMLTextAreaElement
    autoResizeTextarea(textarea)
  }

  // 调整所有 textarea 的高度
  const resizeAllTextareas = () => {
    nextTick(() => {
      textareaRefs.forEach(textarea => {
        if (textarea) {
          autoResizeTextarea(textarea)
        }
      })
    })
  }

  return {
    autoResizeTextarea,
    setTextareaRef,
    handleTextareaInput,
    resizeAllTextareas
  }
}

