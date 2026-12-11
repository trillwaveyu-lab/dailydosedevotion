"""Original devotional prompts; no network or AI service required."""
REFLECTIONS = {
'eucharist': 'It is easy to approach faith as another task to complete. The Eucharist invites us instead to receive Christ himself, with gratitude and reverence. Before your next Mass, take a moment to prepare your heart for that encounter.',
'mary': 'Mary teaches us that holiness begins with openness to God, not with having every answer. Her life points us toward her Son. Where might we imitate her trust today?',
'church': 'Faith is not meant to be lived in isolation. Christ gathers us into his Church, where we receive the sacraments and learn to bear one another’s burdens. Consider how you can serve your parish this week.',
'confession': 'We do not need to hide our failures from God. In the sacrament of Reconciliation, Christ offers forgiveness and invites us to begin again. Make room for an honest examination of conscience today.',
'faith_works': 'God’s grace is a gift, not something we earn. Yet living faith calls us to respond in love. What small act of mercy could make your faith visible today?',
'advent': 'Advent asks us to make room for Christ amid the noise of ordinary life. The Church teaches us to wait with hope, remembering his first coming and looking toward his return. What distraction could you set aside for prayer today?',
'christmas': 'The Incarnation reminds us that God draws near to humanity in humility. Let the joy of Christ’s birth shape the way we welcome and care for others today.',
'lent': 'Lent is an invitation to conversion rather than a contest in self-denial. Through prayer, fasting and almsgiving, we learn to turn our hearts toward God. Choose one concrete act of repentance today.',
'easter': 'The Resurrection gives Christian hope its foundation. Even when suffering remains, death does not have the final word. Bring one fear before the risen Christ in prayer today.',
'pentecost': 'The Holy Spirit strengthens the Church and calls each of us toward holiness. Rather than relying only on our own plans, ask the Spirit for wisdom and courage today.',
'hope': 'Christian hope is not the promise of an easy life. It is confidence in God’s faithfulness even when we cannot see the way forward. Bring your worries to Christ in prayer, and consider how the sacraments can sustain you.',
'prayer': 'Prayer is not merely a way to ask for things. It is a relationship with God that shapes our desires and teaches us to listen. Set aside a few quiet minutes today to pray with Scripture.',
'mercy': 'Receiving God’s mercy challenges us to extend mercy to others. Forgiveness does not require ignoring injustice, but it does invite us away from vengeance. Ask Christ for the grace to take one step toward mercy today.',
'charity': 'Catholic life calls us to love God and our neighbor in concrete ways. A quiet act of service can be a real response to grace. Who needs your attention or help today?',
'baptism': 'Baptism joins us to Christ and begins a life of grace in his Church. Remember that our identity is not measured by worldly success. Renew your commitment to live as a disciple today.',
'anointing': 'The Church accompanies the sick through prayer and the sacrament of Anointing. Suffering need not be faced alone. Consider reaching out to someone who is ill or isolated today.',
'marriage': 'Christian marriage calls spouses to faithful, self-giving love sustained by grace. Ordinary acts of patience and service matter. Pray for married couples and families today.',
'saints': 'The communion of saints reminds us that holiness is a shared calling. We can ask the saints to pray for us as we seek to follow Christ. Choose a saint whose example encourages you today.',
'prayer_dead': 'Catholics pray for the departed in hope of God’s mercy. Love does not end at death. Offer a prayer today for those who have died, especially those who have no one to remember them.',
 'tradition': 'The apostolic faith is handed on through Sacred Scripture and Sacred Tradition. We receive it as a gift rather than inventing it anew. Take time to learn something about the faith the Church has preserved.',
 'faith': 'Faith invites us to entrust ourselves to God even when understanding is incomplete. Ask for the grace to respond to him with both trust and action today.',
 'perseverance': 'Growth in holiness often happens through small, faithful choices rather than dramatic victories. Ask God for the grace to persevere in the duties of today.',
 'family': 'The family is a place where love, patience and forgiveness can become daily habits. Consider one practical way to honor and care for those entrusted to you.',
 'holiness': 'Holiness is a response to God’s grace, not a performance for others. Ask Christ to purify your intentions and help you love with an undivided heart.',
 'peace': 'Christian peace calls us toward reconciliation and justice, not indifference. Ask God to help you become a peacemaker in one difficult relationship today.',
}
SPECIFIC = {'John 6:35': 'We spend so much of our lives seeking fulfillment in things that cannot satisfy the deepest hunger of the heart. Christ offers himself as the bread of life. As Catholics, we encounter this gift in a profound way in the Eucharist. What are we hungry for today, and are we making room for Christ?', 'Isaiah 9:6': 'Isaiah’s promise of a child invites us to reflect on the surprising humility of God’s saving work. Christians see its fulfillment in Christ. In Advent, we can prepare for him not by making everything perfect, but by making room for prayer and love.', 'Matthew 11:28': 'We can become so accustomed to carrying our burdens that we forget to bring them to Christ. His invitation to rest is not a promise that every difficulty disappears. It is a call to trust him. Take a moment today to lay your worries before him in prayer.'}
def reflection(ref, theme):
    return SPECIFIC.get(ref) or REFLECTIONS.get(theme) or 'Read this passage slowly and consider it within its wider biblical context. The Catholic practice of lectio divina invites us to listen to Scripture, respond in prayer and carry what we learn into daily life. What might you bring before God in prayer today?'
