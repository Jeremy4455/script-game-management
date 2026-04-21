<template>
  <div class="cs-container">
    <el-card class="cs-card">
      <template #header>
        <div class="cs-header">
          <span>智能客服</span>
          <el-button size="small" @click="transferHuman">转人工客服</el-button>
        </div>
      </template>

      <div class="chat-messages" ref="messageContainer">
        <div v-for="(msg, idx) in messages" :key="idx" :class="['message', msg.role]">
          <div class="bubble">{{ msg.content }}</div>
        </div>
        <div v-if="isTyping" class="message bot">
          <div class="bubble typing-bubble">
            <span class="dot"></span><span class="dot"></span><span class="dot"></span>
          </div>
        </div>
      </div>

      <div class="quick-actions" v-if="messages.length <= 1">
        <el-button size="small" @click="sendQuick('我想拼本')">我想拼本</el-button>
        <el-button size="small" @click="sendQuick('推荐剧本')">推荐剧本</el-button>
        <el-button size="small" @click="sendQuick('退款流程')">退款流程</el-button>
        <el-button size="small" @click="sendQuick('游戏规则')">游戏规则</el-button>
      </div>

      <div class="chat-input">
        <el-input
          v-model="input"
          placeholder="输入消息..."
          @keyup.enter="sendMessage"
          :disabled="isTyping"
        >
          <template #append>
            <el-button @click="sendMessage" :loading="isTyping">发送</el-button>
          </template>
        </el-input>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, nextTick, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { getOpenSessions } from '@/api/sessions'
import { getScripts } from '@/api/scripts'
import { ElMessage } from 'element-plus'

const router = useRouter()
const messages = ref([
  { role: 'bot', content: '你好！我是剧本杀智能客服。我可以帮你拼本、推荐剧本、解答疑问。有什么可以帮你的吗？' }
])
const input = ref('')
const isTyping = ref(false)
const messageContainer = ref(null)

function scrollToBottom() {
  nextTick(() => {
    if (messageContainer.value) {
      messageContainer.value.scrollTop = messageContainer.value.scrollHeight
    }
  })
}

function sendQuick(text) {
  input.value = text
  sendMessage()
}

async function sendMessage() {
  const text = input.value.trim()
  if (!text || isTyping.value) return

  messages.value.push({ role: 'user', content: text })
  input.value = ''
  isTyping.value = true
  scrollToBottom()

  await processIntent(text)
}

async function processIntent(text) {
  await new Promise(r => setTimeout(r, 800))

  if (text.includes('拼本') || text.includes('加入') || text.includes('场次')) {
    await handlePinBen()
  } else if (text.includes('推荐') || text.includes('剧本')) {
    await handleRecommend()
  } else if (text.includes('退款') || text.includes('退钱')) {
    messages.value.push({ role: 'bot', content: '退款流程：1. 进入"我的预约"页面 2. 点击对应预约的"取消"按钮 3. 已支付的订单将在1-3个工作日内原路退回定金。如有疑问请联系人工客服。' })
  } else if (text.includes('规则') || text.includes('玩法')) {
    messages.value.push({ role: 'bot', content: '剧本杀基本流程：1. 选择剧本并分配角色 2. 阅读角色剧本 3. 开场自我介绍 4. 搜证环节 5. 推理讨论 6. 投票找出凶手。每场约2-4小时，DM会全程引导。' })
  } else if (text.includes('人工')) {
    messages.value.push({ role: 'bot', content: '正在为您转接人工客服，请稍候...' })
  } else {
    messages.value.push({ role: 'bot', content: '我理解您的需求。您可以问我关于拼本、剧本推荐、退款、游戏规则等问题。或者直接点击"转人工客服"获取帮助。' })
  }

  isTyping.value = false
  scrollToBottom()
}

async function handlePinBen() {
  try {
    const { data } = await getOpenSessions()
    const sessions = (data.results || data || []).slice(0, 3)
    if (sessions.length === 0) {
      messages.value.push({ role: 'bot', content: '暂时没有拼本场次，您可以预约一场！' })
      return
    }
    let reply = '为您找到以下拼本场次：\n\n'
    for (const s of sessions) {
      reply += `📖 ${s.script_detail?.name}\n👤 DM: ${s.dm_detail?.nickname}\n🕐 ${new Date(s.start_time).toLocaleString('zh-CN')}\n👥 ${s.current_player_count}/${s.script_detail?.player_count}人\n\n`
    }
    reply += '点击"查看拼本"可以加入场次哦！'
    messages.value.push({ role: 'bot', content: reply })
  } catch {
    messages.value.push({ role: 'bot', content: '抱歉，获取拼本信息失败，请稍后再试。' })
  }
}

async function handleRecommend() {
  try {
    const { data } = await getScripts({ page_size: 3 })
    const scripts = data.results || data
    let reply = '为您推荐以下热门剧本：\n\n'
    for (const s of scripts) {
      reply += `📖 ${s.name} | ${s.tags?.join('/') || '无标签'} | ${s.player_count}人 | ¥${s.price} | 评分 ${s.average_rating?.toFixed(1) || '暂无'}\n\n`
    }
    messages.value.push({ role: 'bot', content: reply })
  } catch {
    messages.value.push({ role: 'bot', content: '抱歉，获取推荐失败，请稍后再试。' })
  }
}

function transferHuman() {
  ElMessage.info('人工客服功能开发中，敬请期待')
}

onMounted(scrollToBottom)
</script>

<style scoped>
.cs-container { max-width: 800px; margin: 0 auto; padding: 20px; }
.cs-card { height: calc(100vh - 120px); display: flex; flex-direction: column; }
.cs-header { display: flex; justify-content: space-between; align-items: center; }
.chat-messages { flex: 1; overflow-y: auto; padding: 20px 0; }
.message { display: flex; margin-bottom: 16px; }
.message.user { justify-content: flex-end; }
.message.bot { justify-content: flex-start; }
.bubble {
  max-width: 70%;
  padding: 10px 16px;
  border-radius: 12px;
  line-height: 1.6;
  white-space: pre-wrap;
}
.message.user .bubble { background: #409eff; color: #fff; }
.message.bot .bubble { background: #f0f2f5; color: #333; }
.typing-bubble { display: flex; gap: 4px; }
.dot { width: 8px; height: 8px; border-radius: 50%; background: #999; animation: bounce 1.4s infinite; }
.dot:nth-child(2) { animation-delay: 0.2s; }
.dot:nth-child(3) { animation-delay: 0.4s; }
@keyframes bounce { 0%, 80%, 100% { transform: scale(0); } 40% { transform: scale(1); } }
.quick-actions { padding: 10px 0; border-top: 1px solid #eee; }
.quick-actions .el-button { margin: 4px; }
.chat-input { padding-top: 10px; border-top: 1px solid #eee; }
</style>
