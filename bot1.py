import os
import discord
from discord import app_commands
import json
import os
import random
from datetime import date

TOKEN = os.getenv("TOKEN")

GUILD_ID = 1495274452747817061

intents = discord.Intents.default()

DATA_FILE = "hoso.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return {}

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


class MyClient(discord.Client):
    def __init__(self):
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        guild = discord.Object(id=GUILD_ID)
        synced = await self.tree.sync(guild=guild)
        print(f"Đã đồng bộ {len(synced)} lệnh")


client = MyClient()

guild = discord.Object(id=GUILD_ID)


@client.event
async def on_ready():
    print(f"Bot online: {client.user}")


# =========================
# TẠO HỒ SƠ
# =========================
@client.tree.command(
    name="taohoso",
    description="Tạo hồ sơ tu luyện",
    guild=guild
)
async def taohoso(interaction: discord.Interaction):

    data = load_data()
    uid = str(interaction.user.id)

    if uid in data:
        await interaction.response.send_message(
            "❌ Bạn đã có hồ sơ rồi!"
        )
        return

    data[uid] = {
        "tu_chat": None,
        "chung_toc": None,
        "canh_gioi": "Phàm Nhân",
        "exp": 0,
        "nguyen_thach": 100,
        "tien_nguyen_thach": 0,
        "last_daily": ""
}
    save_data(data)

    await interaction.response.send_message(
        "✅ Tạo hồ sơ thành công!\nDùng /chungtoc và /khaikhieu để bắt đầu."
    )


# =========================
# CHỦNG TỘC
# =========================
@client.tree.command(
    name="chungtoc",
    description="Thức tỉnh chủng tộc",
    guild=guild
)
async def chungtoc(interaction: discord.Interaction):

    data = load_data()
    uid = str(interaction.user.id)

    if uid not in data:
        await interaction.response.send_message(
            "❌ Hãy dùng /taohoso trước!"
        )
        return

    if data[uid]["chung_toc"] is not None:
        await interaction.response.send_message(
            f"❌ Bạn đã có chủng tộc: {data[uid]['chung_toc']}"
        )
        return

    races = [
        "Nhân Tộc",
        "Mao Nhân",
        "Hồn Nhân",
        "Vũ Nhân",
        "Giao Nhân",
        "Thạch Nhân",
        "Tuyết Nhân",
        "Mặc Nhân",
        "Đản Nhân",
        "Thú Nhân",
        "Tiểu Nhân"
    ]

    weights = [50, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]

    race = random.choices(
        races,
        weights=weights,
        k=1
    )[0]

    data[uid]["chung_toc"] = race
    save_data(data)

    embed = discord.Embed(
        title="🌟 Thức Tỉnh Chủng Tộc",
        color=0xFFD700
    )

    embed.add_field(
        name="🧬 Chủng Tộc",
        value=race,
        inline=False
    )

    await interaction.response.send_message(embed=embed)


# =========================
# KHAI KHIẾU
# =========================
@client.tree.command(
    name="khaikhieu",
    description="Khai khiếu",
    guild=guild
)
async def khaikhieu(interaction: discord.Interaction):

    data = load_data()
    uid = str(interaction.user.id)

    if uid not in data:
        await interaction.response.send_message(
            "❌ Hãy dùng /taohoso trước!"
        )
        return

    if data[uid]["tu_chat"] is not None:
        await interaction.response.send_message(
            "❌ Bạn đã khai khiếu rồi!"
        )
        return

    tu_chat = random.choices(
        ["Giáp Đẳng", "Ất Đẳng", "Bính Đẳng", "Đinh Đẳng"],
        weights=[10, 20, 30, 40],
        k=1
    )[0]

    data[uid]["tu_chat"] = tu_chat
    data[uid]["canh_gioi"] = "Nhất Chuyển Cổ Sư"

    save_data(data)

    embed = discord.Embed(
        title="🌟 Khai Khiếu Thành Công",
        color=0xFFD700
    )

    embed.add_field(
        name="🧬 Tư Chất",
        value=tu_chat,
        inline=False
    )

    embed.add_field(
        name="🏆 Cảnh Giới",
        value="Nhất Chuyển Cổ Sư",
        inline=False
    )

    embed.add_field(
        name="🎉 Chúc Mừng",
        value="Từ hôm nay ngươi đã bước lên con đường tu luyện!",
        inline=False
    )

    await interaction.response.send_message(embed=embed)


# =========================
# HỒ SƠ
# =========================
@client.tree.command(
    name="hoso",
    description="Xem hồ sơ",
    guild=guild
)
async def hoso(interaction: discord.Interaction):

    data = load_data()
    uid = str(interaction.user.id)

    if uid not in data:
        await interaction.response.send_message(
            "❌ Bạn chưa có hồ sơ!\nDùng /taohoso trước."
        )
        return

    hs = data[uid]

    embed = discord.Embed(
        title=f"🧙 Hồ Sơ Tu Luyện - {interaction.user.display_name}",
        color=0x00FF99
    )

    embed.add_field(
        name="🏆 Cảnh Giới",
        value=hs["canh_gioi"],
        inline=False
    )

    embed.add_field(
        name="🧬 Chủng Tộc",
        value=hs.get("chung_toc") or "Chưa thức tỉnh",
        inline=False
    )

    embed.add_field(
        name="⭐ Kinh Nghiệm",
        value=f"{hs['exp']}/500",
        inline=False
    )

    embed.add_field(
        name="💰 Nguyên Thạch",
        value=str(hs["nguyen_thach"]),
        inline=False
    )

    embed.add_field(
        name="✨ Tiên Nguyên Thạch",
        value=str(hs["tien_nguyen_thach"]),
        inline=False
    )

    embed.add_field(
        name="🐛 Cổ Trùng Trong Túi",
        value="0 con",
        inline=False
    )

    embed.add_field(
        name="🛠️ Dụng Cụ Sở Hữu",
        value="0 món",
        inline=False
    )

    embed.add_field(
        name="💪 Sức Mạnh Chiến Đấu",
        value="0",
        inline=False
    )

    embed.add_field(
        name="⚔️ Cổ Trùng Trang Bị Chiến Đấu",
        value="❌ Chưa trang bị cổ trùng nào",
        inline=False
    )

    embed.add_field(
        name="💡 Hướng Dẫn",
        value="Dùng /equip <tên> để trang bị",
        inline=False
    )

    embed.add_field(
        name="🔥 Sát Chiêu Trang Bị",
        value="❌ Không có sát chiêu nào được trang bị",
        inline=False
    )

    await interaction.response.send_message(embed=embed)


# =========================
# ĐIỂM DANH
# =========================
@client.tree.command(
    name="daily",
    description="Điểm danh nhận nguyên thạch",
    guild=guild
)
async def daily(interaction: discord.Interaction):

    data = load_data()
    uid = str(interaction.user.id)

    if uid not in data:
        await interaction.response.send_message(
            "❌ Hãy dùng /taohoso trước!"
        )
        return

    if "last_daily" not in data[uid]:
        data[uid]["last_daily"] = ""

    today = str(date.today())

    if data[uid]["last_daily"] == today:
        await interaction.response.send_message(
            "❌ Hôm nay bạn đã điểm danh rồi!"
        )
        return

    reward = 200

    data[uid]["last_daily"] = today
    data[uid]["nguyen_thach"] += reward

    save_data(data)

    await interaction.response.send_message(
        f"🎁 Điểm danh thành công!\n💰 +{reward} Nguyên Thạch"
    )

client.run(TOKEN)